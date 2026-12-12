# SPDX-FileCopyrightText: 2021-2026 CERN.
# SPDX-License-Identifier: MIT

"""Base data stream."""

from flask import current_app
from invenio_access.permissions import system_identity, system_user_id
from invenio_access.utils import get_identity
from invenio_accounts.proxies import current_datastore
from invenio_base.utils import obj_or_import_string
from invenio_jobs.logging.jobs import EMPTY_JOB_CTX, job_context
from invenio_jobs.proxies import current_runs_service

from .errors import IncompleteReadError, ReaderError, TransformerError, WriterError


class StreamEntry:
    """Object to encapsulate streams processing."""

    def __init__(self, entry, record=None, errors=None, op_type=None, exc=None):
        """Constructor for the StreamEntry class.

        :param entry (object): The entry object, usually a record dict.
        :param record (object): The record object, usually a record class.
        :param errors (list, optional): List of errors. Defaults to None.
        :param op_type (str, optional): The operation type. Defaults to None.
        :param exc (str, optional): The raised unhandled exception. Defaults to None.
        """
        self.entry = entry
        self.record = record
        self.filtered = False
        self.errors = errors or []
        self.op_type = op_type
        self.exc = exc

    def log_errors(self, logger=None):
        """Log the errors using the provided logger or the default logger.

        :param logger (logging.Logger, optional): Logger instance to use. Defaults to None.
        """
        if logger is None:
            logger = current_app.logger
        for error in self.errors:
            # Warning to avoid Sentry spam, as we are anyways attaching the error to the StreamEntry
            logger.warning("Error in entry: %s", error, extra={"entry": self.entry})
        if self.exc:
            # Exception to log the full stack trace
            logger.exception(
                "Exception in entry: %s",
                self.exc,
                extra={"entry": self.entry, "exception": self.exc},
            )


class DataStream:
    """Data stream."""

    def __init__(
        self,
        readers,
        writers,
        transformers=None,
        batch_size=100,
        write_many=False,
        run_subtasks=True,
        filters=None,
        *args,
        **kwargs,
    ):
        """Constructor.

        :param readers: an ordered list of readers.
        :param writers: an ordered list of writers.
        :param transformers: an ordered list of transformers to apply.
        """
        self._readers = readers
        self._transformers = transformers
        self._writers = writers
        self.batch_size = batch_size
        self.write_many = write_many
        self.run_subtasks = run_subtasks
        self._filters = [obj_or_import_string(f) for f in filters or []]

    def filter(self, stream_entry, *args, **kwargs):
        """Checks if an stream_entry should be filtered out (skipped)."""
        for f in self._filters:
            result = f(stream_entry)
            if result:
                current_app.logger.debug(f"Filtering entry: {stream_entry.entry}")
                return True
        return False

    def process_batch(self, batch):
        """Process a batch of entries."""
        current_app.logger.info(f"Processing batch of size: {len(batch)}")
        if job_context.get() is not EMPTY_JOB_CTX:
            run_id = job_context.get()["run_id"]
            current_runs_service.add_total_entries(
                system_identity,
                run_id=run_id,
                job_id=job_context.get()["job_id"],
                total_entries=len(batch),
            )
        transformed_entries = []
        transformed_entries_with_errors = []
        for stream_entry in batch:
            if stream_entry.errors:
                yield stream_entry  # reading errors
            else:
                transformed_entry = self.transform(stream_entry)
                if transformed_entry.errors:
                    transformed_entries_with_errors.append(transformed_entry)
                    yield transformed_entry
                elif transformed_entry.filtered or self.filter(transformed_entry):
                    transformed_entry.filtered = True
                    yield transformed_entry
                else:
                    transformed_entries.append(transformed_entry)
        if transformed_entries_with_errors:
            current_app.logger.warning(
                "Skipping %s transformed entries with errors.",
                len(transformed_entries_with_errors),
            )
        if transformed_entries:
            if self.write_many:
                yield from self.batch_write(transformed_entries)
            else:
                yield from (self.write(entry) for entry in transformed_entries)

    def process(self, *args, **kwargs):
        """Iterates over the entries.

        Uses the reader to get the raw entries and transforms them.
        It will iterate over the `StreamEntry` objects returned by
        the reader, apply the transformations and yield the result of
        writing it.
        """
        current_app.logger.info("Starting data stream processing")
        batch = []
        try:
            for stream_entry in self.read():
                batch.append(stream_entry)
                if len(batch) >= self.batch_size:
                    current_app.logger.debug(f"Processing batch of size: {len(batch)}")
                    yield from self.process_batch(batch)
                    batch = []
        except IncompleteReadError:
            # Reader finished early after yielding entries; flush the last batch
            # before surfacing the incomplete read to the caller.
            if batch:
                current_app.logger.debug(
                    f"Processing final batch of size: {len(batch)}"
                )
                yield from self.process_batch(batch)
            raise

        # Process any remaining entries in the last batch
        if batch:
            current_app.logger.debug(f"Processing final batch of size: {len(batch)}")
            yield from self.process_batch(batch)

    def read(self):
        """Recursively read the entries."""
        current_app.logger.debug("Reading entries from readers")

        def pipe_gen(gen_funcs, piped_item=None):
            _gen_funcs = list(gen_funcs)  # copy to avoid modifying ref list
            # use and remove the current generator
            current_gen_func = _gen_funcs.pop(0)
            for item in current_gen_func(piped_item):
                try:
                    # exhaust iterations of subsequent generators
                    if _gen_funcs:
                        yield from pipe_gen(_gen_funcs, piped_item=item)
                    # there is no subsequent generator, return the current item
                    else:
                        yield StreamEntry(item)
                except ReaderError as err:
                    yield StreamEntry(
                        entry=item,
                        errors=[f"{current_gen_func.__qualname__}: {str(err)}"],
                    )

        read_gens = [r.read for r in self._readers]
        yield from pipe_gen(read_gens)

    def transform(self, stream_entry, *args, **kwargs):
        """Apply the transformations to an stream_entry."""
        current_app.logger.debug(f"Transforming entry: {stream_entry.entry}")
        for transformer in self._transformers:
            try:
                stream_entry = transformer.apply(stream_entry)
            except TransformerError as err:
                stream_entry.errors.append(
                    f"{transformer.__class__.__name__}: {str(err)}"
                )
                return stream_entry  # break loop

        return stream_entry

    def _prepare_async_context(self):
        """Prepare the async context for writers."""
        job_ctx = job_context.get()
        run_id = job_ctx.get("run_id")
        identity_id = job_ctx.get("identity_id")
        job_id = job_ctx.get("job_id")
        # System user needs to be handled separately because it doesn't exist in the database
        if identity_id == system_user_id:
            identity = system_identity
        else:
            user = current_datastore.get_user(identity_id)
            if user is None:
                raise ValueError(f"User with ID:{identity_id} not found.")
            identity = get_identity(user)

        subtask_run = current_runs_service.create_subtask_run(
            identity, parent_run_id=run_id, job_id=job_id
        )
        return str(subtask_run.id)

    def write(self, stream_entry, *args, **kwargs):
        """Write a single stream entry."""
        current_app.logger.debug(f"Writing entry: {stream_entry.entry}")
        for writer in self._writers:
            try:
                if (
                    self.run_subtasks
                    and writer.is_async
                    and job_context.get() is not EMPTY_JOB_CTX
                ):
                    subtask_run_id = self._prepare_async_context()
                    writer.write(stream_entry, subtask_run_id=subtask_run_id)
                else:
                    writer.write(stream_entry)
            except WriterError as err:
                # The actionable bugs are logged as errors to send to Sentry
                current_app.logger.error(
                    "Writer error: %s", str(err), extra={"entry": stream_entry.entry}
                )
                stream_entry.errors.append(f"{writer.__class__.__name__}: {str(err)}")

        return stream_entry

    def batch_write(self, stream_entries, *args, **kwargs):
        """Write a batch of stream entries."""
        current_app.logger.debug(f"Batch writing entries: {len(stream_entries)}")
        for writer in self._writers:
            try:
                if (
                    self.run_subtasks
                    and writer.is_async
                    and job_context.get() is not EMPTY_JOB_CTX
                ):
                    subtask_run_id = self._prepare_async_context()
                    yield from writer.write_many(
                        stream_entries, subtask_run_id=subtask_run_id
                    )
                else:
                    yield from writer.write_many(stream_entries)
            except WriterError as err:
                # The actionable bugs are logged as errors to send to Sentry
                current_app.logger.error("Writer error: %s", str(err))
                for entry in stream_entries:
                    entry.errors.append(f"{writer.__class__.__name__}: {str(err)}")

    def total(self, *args, **kwargs):
        """The total of entries obtained from the origin."""
        raise NotImplementedError()
