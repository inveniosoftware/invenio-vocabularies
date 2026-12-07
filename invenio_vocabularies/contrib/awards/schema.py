# SPDX-FileCopyrightText: 2021-2024 CERN.
# SPDX-License-Identifier: MIT

"""Awards schema."""

from invenio_i18n import lazy_gettext as _
from marshmallow import (
    EXCLUDE,
    Schema,
    ValidationError,
    fields,
    validate,
    validates_schema,
)
from marshmallow_utils.fields import URL, IdentifierSet, ISODateString, SanitizedUnicode
from marshmallow_utils.schemas import IdentifierSchema

from ...services.schema import (
    BaseVocabularySchema,
    ContribVocabularyRelationSchema,
    ModePIDFieldVocabularyMixin,
    i18n_strings,
)
from ..affiliations.config import affiliation_schemes
from ..funders.schema import FunderRelationSchema
from ..subjects.schema import SubjectRelationSchema
from .config import award_schemes


class AwardOrganizationRelationSchema(ContribVocabularyRelationSchema):
    """Schema to define an organization relation in an award.

    `id` is dereferenced against the `affiliations` vocabulary,
    so passing just `{"id": "<ror>"}` populates `name` and
    `identifiers` on read.
    """

    # `ServiceWriter._do_update` merges the dumped entry back in, so the
    # dump-only `identifiers` would fail load validation on re-update without this.
    class Meta:
        """Metadata class."""

        unknown = EXCLUDE

    ftf_name = "name"
    parent_field_name = "organizations"
    name = SanitizedUnicode()
    # Deprecated in favor of `name`; kept so existing data still validates.
    organization = SanitizedUnicode()
    scheme = SanitizedUnicode()
    identifiers = IdentifierSet(
        fields.Nested(
            IdentifierSchema(
                allowed_schemes=affiliation_schemes,
                identifier_required=False,
            )
        ),
        dump_only=True,
    )

    @validates_schema
    def validate_relation_schema(self, data, **kwargs):
        """Accept the legacy free-text `organization` key as alternative to `name`."""
        if data.get("organization"):
            return
        super().validate_relation_schema(data, **kwargs)

    identifiers = IdentifierSet(
        fields.Nested(
            lambda: IdentifierSchema(
                allowed_schemes=affiliation_schemes,
                identifier_required=False,
            )
        ),
        dump_only=True,
    )

    @validates_schema
    def validate_relation_schema(self, data, **kwargs):
        """Accept the legacy free-text `organization` key as alternative to `name`."""
        if data.get("organization"):
            return
        super().validate_relation_schema(data, **kwargs)


class AwardSchema(BaseVocabularySchema, ModePIDFieldVocabularyMixin):
    """Award schema."""

    identifiers = IdentifierSet(
        fields.Nested(
            IdentifierSchema(allowed_schemes=award_schemes, identifier_required=False)
        )
    )
    number = SanitizedUnicode(
        required=True,
        validate=validate.Length(min=1, error=_("Number cannot be blank.")),
    )
    funder = fields.Nested(FunderRelationSchema)

    acronym = SanitizedUnicode()

    program = SanitizedUnicode()

    website = URL()

    short_description = i18n_strings

    subjects = fields.List(fields.Nested(SubjectRelationSchema))

    organizations = fields.List(fields.Nested(AwardOrganizationRelationSchema))

    start_date = ISODateString()

    end_date = ISODateString()

    id = SanitizedUnicode(
        validate=validate.Length(min=1, error=_("PID cannot be blank."))
    )


class AwardRelationSchema(Schema):
    """Award relation schema."""

    id = SanitizedUnicode()
    number = SanitizedUnicode()
    title = i18n_strings
    identifiers = IdentifierSet(
        fields.Nested(
            IdentifierSchema(allowed_schemes=award_schemes, identifier_required=False)
        )
    )
    acronym = SanitizedUnicode()
    program = SanitizedUnicode()

    @validates_schema
    def validate_data(self, data, **kwargs):
        """Validate either id or number/title are present."""
        id_ = data.get("id")
        number = data.get("number")
        title = data.get("title")

        if not id_ and not (number or title):
            raise ValidationError(
                _("An existing id or either number or title must be present."),
                "award",
            )


class FundingRelationSchema(Schema):
    """Funding schema."""

    # Matches invenio-rdm-records' FundingSchema and the funding UI, both of which
    # already require a funder.
    funder = fields.Nested(
        FunderRelationSchema,
        required=True,
        error_messages={"required": _("Funder is required.")},
    )
    award = fields.Nested(AwardRelationSchema)
