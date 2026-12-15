# SPDX-FileCopyrightText: 2021-2024 CERN.
# SPDX-License-Identifier: MIT

"""DataStreams tests."""

import json
import zipfile
from pathlib import Path

import pytest

from invenio_vocabularies.datastreams.datastreams import DataStream
from invenio_vocabularies.datastreams.factories import (
    DataStreamFactory,
    ReaderFactory,
)
from invenio_vocabularies.datastreams.transformers import BaseTransformer
from invenio_vocabularies.datastreams.writers import BaseWriter


@pytest.fixture(scope="module")
def vocabulary_config():
    """Parsed vocabulary configuration."""
    return {
        "transformers": [{"type": "test"}],
        "readers": [
            {
                "type": "test",
                "args": {
                    "origin": [1, -1],
                },
            }
        ],
        "writers": [{"type": "test"}],
    }


def test_base_datastream(app, vocabulary_config):
    datastream = DataStreamFactory.create(
        readers_config=vocabulary_config["readers"],
        transformers_config=vocabulary_config.get("transformers"),
        writers_config=vocabulary_config["writers"],
    )
    stream_iter = datastream.process()

    invalid = next(stream_iter)
    assert invalid.entry == -1
    assert "TestTransformer: Value cannot be negative" in invalid.errors

    valid = next(stream_iter)
    assert valid.entry == 2
    assert not valid.errors


def test_base_datastream_fail_on_write(app, vocabulary_config):
    custom_config = dict(vocabulary_config)
    custom_config["writers"].append(
        {
            "type": "fail",
            "args": {"fail_on": 2},  # 2 means 1 as entry cuz transformers sums 1
        }
    )

    datastream = DataStreamFactory.create(
        readers_config=vocabulary_config["readers"],
        transformers_config=vocabulary_config.get("transformers"),
        writers_config=vocabulary_config["writers"],
    )

    stream_iter = datastream.process()

    # failed on the previous but can process the next
    invalid_tr = next(stream_iter)
    assert invalid_tr.entry == -1
    assert "TestTransformer: Value cannot be negative" in invalid_tr.errors

    invalid_wr = next(stream_iter)
    assert invalid_wr.entry == 2  # entry got transformed
    assert "FailingTestWriter: 2 value found." in invalid_wr.errors


@pytest.fixture(scope="function")
def zip_file(json_list):
    """Creates a Zip file with three files inside.

    The first file should return two json elements.
    The second file should fail.
    The third file should return two json elements.
    """

    def _correct_file(archive, idx):
        correct_file = Path(f"correct_{idx}.json")
        with open(correct_file, "w") as file:
            json.dump(json_list, file)
        archive.write(correct_file)
        correct_file.unlink()

    filename = Path("reader_test.zip")
    with zipfile.ZipFile(file=filename, mode="w") as archive:
        _correct_file(archive, 1)
        errored_file = Path("errored.json")
        with open(errored_file, "w") as file:
            file.write(  # to dump incorrect json format
                # missing comma and closing bracket
                '[{"test": {"inner": "value"}{"test": {"inner": "value"}}]'
            )
        archive.write(errored_file)
        _correct_file(archive, 2)
        errored_file.unlink()

    yield filename

    filename.unlink()  # delete created file


def test_piping_readers(app, zip_file, json_element):
    ds_config = {
        "readers": [
            {
                "type": "zip",
                "args": {
                    "origin": "reader_test.zip",
                    "regex": "\\.json$",
                },
            },
            {"type": "json"},
        ],
        "writers": [{"type": "test"}],
    }

    datastream = DataStreamFactory.create(
        readers_config=ds_config["readers"],
        writers_config=ds_config["writers"],
    )
    expected_errors = [
        "ZipReader.read: Cannot decode JSON file errored.json: Expecting ',' delimiter: line 1 column 29 (char 28)"  # noqa
    ]

    iter = datastream.process()
    for count, entry in enumerate(iter, start=1):
        if count != 1:  # First one is always errored ones
            assert entry.entry == json_element
        else:
            # assert the second file fails
            assert entry.entry.name == "errored.json"
            assert entry.errors == expected_errors

    assert count == 5  # 2 good + 1 bad + 2 good


def test_datastream_filter_skips_entries(app, vocabulary_config):
    custom_config = dict(vocabulary_config)
    datastream = DataStreamFactory.create(
        readers_config=custom_config["readers"],
        transformers_config=custom_config.get("transformers"),
        writers_config=custom_config["writers"],
        filters=[lambda stream_entry: stream_entry.entry == 2],
    )
    stream_iter = datastream.process()

    entry = next(stream_iter)
    assert entry.filtered is True
    assert not entry.errors

    invalid = next(stream_iter)
    assert invalid.errors


def test_datastream_skips_entries_filtered_by_transformer(app):
    """A transformer can mark an entry as filtered, and it is then not written."""
    written = []

    class OddFilter(BaseTransformer):
        """Filters odd entries."""

        def apply(self, stream_entry, *args, **kwargs):
            """Mark odd entries as filtered."""
            stream_entry.filtered = stream_entry.entry % 2 == 1
            return stream_entry

    class Recorder(BaseWriter):
        """Records written entries."""

        def write(self, stream_entry, *args, **kwargs):
            """Record the written entry."""
            written.append(stream_entry.entry)
            return stream_entry

        def write_many(self, stream_entries, *args, **kwargs):
            """NOP write."""

    datastream = DataStream(
        readers=[
            ReaderFactory.create({"type": "test", "args": {"origin": [1, 2, 3, 4]}})
        ],
        transformers=[OddFilter()],
        writers=[Recorder()],
    )
    results = [(entry.entry, entry.filtered) for entry in datastream.process()]

    assert written == [2, 4]
    assert results == [(1, True), (3, True), (2, False), (4, False)]
