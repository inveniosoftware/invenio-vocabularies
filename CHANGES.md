<!--
SPDX-FileCopyrightText: 2020-2025 CERN.
SPDX-FileCopyrightText: 2024-2026 Graz University of Technology.
SPDX-FileCopyrightText: 2026 KTH Royal Institute of Technology.
SPDX-FileCopyrightText: 2026 TU Wien.
SPDX-License-Identifier: MIT
-->

# Changes

## Version v15.0.1 (released 2026-11-23)

- fix(orcid): update lambda file S3 bucket name

## Version v15.0.0 (released 2026-11-10)

- chore(setup): bump dependencies
- feat: upgrade to react 18

## Version v14.6.0 (released 2026-11-04)

- feat(awards): configurable CORDIS insert/update
- feat(datastreams): support configurable filter functions
- Update ORCID summaries bucket name

## Version v14.5.0 (released 2026-09-29)

- feat(datastreams): raise IncompleteReadError for partial reads

## Version v14.4.0 (released 2026-09-21)

- refactor(schema): Use reusable IdentifierSchema instances instead of partial calls

## Version v14.3.2 (released 2026-08-18)

- fix(awards): make `funder` required

## Version v14.3.1 (released 2026-08-12)

- Patch retrigger because of GH actions workflow failure.

## Version v14.3.0 (released 2026-08-12)

- feat(awards): add website field populated from CORDIS
- fix(contrib): display all funders api search results

## Version v14.2.1 (released 2026-08-03)

- fix(datastreams): log write_entry failures with a stack trace
- fix(ror): drop invalid string default for domains
- fix(datastreams): allow overriding writer defaults
- cli: document import and update command difference

## Version v14.2.0 (released 2026-07-24)

- feat(ror): updated datastream & mappings to include website & domains
- feat(awards): add grant DOI identifier in cordis datastream
- feat(awards): add all awards fields in cordis datastream
- feat(awards): default PIC mapping source to published Zenodo DOI
- feat(awards): accept name as organizations free-text label
- feat(awards): resolve CORDIS PICs to ROR ids on import
- refactor(common): extract DOI signposting helper
- feat(awards): dereference organizations against affiliations vocabulary
- feat(awards): add short description in cordis datastream
- fix(datastreams): OpenAIREHTTPReader allowing to match several tar filenames

## Version v14.1.0 (released 2026-07-16)

- fix(datastreams): omit entry payload from skipped-entry logs
- fix(contrib): adding custom funders
- chore(setup): migrate from setuptools to hatchling
- chore(format): reformat with black
- jobs: configured job for inserting EDMO affiliations

## Version v14.0.0 (released 2026-06-18)

- chore(setup): bump dependencies
- chore(git-blame): ignore the SPDX license header commit
- chore(licenses): update license headers to use SPDX
- funding: make funding item button order match
- fix(datastreams): fix OAIPMHReader default parameters

## Version v13.0.0 (released 2026-06-05)

- chore(setup): bump dependencies
- fix(schema): use SanitizedUnicode for i18n_strings values

## Version v12.0.0 (released 2026-05-29)

- chore(setup): bump dependencies

## Version v11.1.2 (released 2026-05-04)

- fix(datastreams): Log ORCID read errors as warnings
- fix(datastreams): replace f-strings in logging calls with %s formatting

## Version v11.1.1 (released 2026-04-23)

- fix(names): skip invalid ORCID entries

## Version v11.1.0 (released 2026-04-22)

- feat: added run_subtasks flag in datastream writer

## Version v11.0.1 (released 2026-03-19)

- fix(setup): register missing orcid_job

## Version v11.0.0 (released 2026-03-17)

- change(setup): upgrade invenio-jobs
- feat(jobs): registered job to import euroscivoc subjects
- add(awards): updated config with openaire funder prefix

## Version v10.1.0 (released 2026-02-16)

- datastream: formatting and refactor updates
- datastream: added user agent in reader http request
- orcid: replaced error with warning for missing name

## Version v10.0.0 (released 2026-01-31)

- refactor: context_schema instead of self.context
- refactor: deduplicate code ModePIDFieldVocabularyMixin
- chore(black): update formatting to >= 26.0
- refactor: refactor some resource tests for clarity + rm unused imports
- chore+fix: replace deprecated usage of Link
- chore(setup): bump dependencies
- fix(chore): DeprecationWarning stdlib

## Version v9.1.2 (released 2025-12-17)

- fix: ChangedInMarshmallow4Warning
- Updated file pattern in ROR dump

## Version v9.1.1 (released 2025-10-01)

- ui installation: bump react-overridable version

## Version v9.1.0 (released 2025-10-01)

- installation: bump major version of invenio-jobs

## Version v9.0.0 (released 2025-09-05)

- setup: bump major version of invenio-jobs

## Version v8.3.0 (released 2025-07-31)

- subjects: Add search scheme field configuration to enable composite and filter query support in subject search functionality

## Version v8.2.1 (released 2025-07-21)

- fix(jobs): remove string casts from since

## Version v8.2.0 (released 2025-07-17)

- tasks: fix error name
- i18n: pulled translations
- chore: removed pycountry pinning to <23
- datastreams: Add skip warning for errored transformed entries
- names: datastreams: write and display errors instead of raise
- i18n: include additional .po files in MANIFEST.in
- i18n: compile js msgs
- i18n: force pull languages
- i18n: run js extract msgs
- i18n: refactor compile catalog
- i18n: run py extract msgs

## Version v8.1.0 (released 2025-07-03)

- fix: SADeprecationWarning
- ror: fix handling of _since as "None"
- chore: fix wrong module export strings
- datastreams: add ror-http to funders and affiliations

## Version v8.0.1 (released 2025-06-11)

- funding: added fieldpath prop for feedback label

## Version v8.0.0 (released 2025-06-03)

- setup: bump major dependencies

## Version v7.5.0 (released 2025-06-03)

- jobs: ORCID job update instead of import (insert-only)
- readers: add SPARQLReader client params to allow setting user_agent (#472)
- chore(i18n): removed deprecated languages from i18next
- chore(tests): update MANIFEST.in
- chore(i18n): init catalog & extract messages
- refactor(i18n): use vocabularies i18next for funding ui
- config: update idutils imports
- logging: add basic logging for ROR HTTP reader
- names: ORCID Public Data Sync: detect default keys

## Version v7.4.0 (released 2025-04-28)

- i18n: Fix untranslated strings in vocabularies
- logging: add basic logging for ORCID

## Version v7.3.0 (released 2025-03-18)

- form: funding: use FeedbackLabel and add error styling

## Version v7.2.1 (released 2025-03-17)

- subjects: Keep bool_prefix clause for suggest search

## Version v7.2.0 (released 2025-03-10)

- search: fix too many clauses on affiliation search
- search: remove redundant fields from affiliation and funders search
- nvs subjects: fix deprecated subjects skipping (raise skipped)

## Version v7.1.0 (released 2025-02-20)

- subjects: renamed bodc to nvs
- bodc: updated file uri & subject label

## Version v7.0.0 (released 2025-02-13)

- Promote to stable release
- jobs: apply code upgrades

## Version v7.0.0.dev2 (released 2025-01-23)

## Version v7.0.0.dev1 (released 2024-12-12)

- comp: make compatible to flask-sqlalchemy>=3.1
- setup: change to reusable workflows
- setup: bump major dependencies

## Version v6.11.0 (released 2024-12-13)

- names: fix acronym in marshamllow schema

## Version v6.10.1 (released 2024-12-12)

- names: drop unique id on the internal id

## Version v6.10.0 (released 2024-12-12)

- names: add internal id column to the name_metadata db

## Version v6.9.0 (released 2024-12-09)

- schema: added identifiers in affiliations relation

## Version v6.8.0 (released 2024-12-09)

- names: extract affiliation identifiers from employments
- names: optimize memory usage on ORCID sync
- subjects: improve search with CompositeSuggestQueryParser
- subjects: added datastream for bodc

## Version v6.7.0 (released 2024-11-27)

- contrib: improve search accuracy for names, funders, affiliations
- names: add affiliation acronym in mappings and schema
  - Dereferences the affiliation `acronym` when indexing names and serving
    REST API results. This is useful for disambiguating authors in search.
- affiliations: move RDF and SPARQL as extra dependencies
  - Moves `rdflib` and `SPARQLWrapper` to extras.
- affiliation: refactored edmo datastreams
- subjects: added datastream for GEMET vocabulary
- awards/schema.py: read app config for alternate funding validation (#429)
- awards: fix description field and mappings
- awards: add fields start/end date and description

## Version v6.6.0 (released 2024-11-15)

- mesh: add title en if not present
- subjects: add subject to search fields
- jobs: add ORCID job
- global: Add unlisted tag
  - This adds a new tag to the vocabularies to allow for unlisted
    vocabularies. This is useful for vocabularies that are not meant to be
    displayed in the UI.
  - This requires to update the names mapping to add the props.

## Version v6.5.0 (released 2024-10-31)

- subjects: euroscivoc: change default to latest version-less URL
- Rename patched filters so the normalizer uses the default ones (#409)
  - rename patched filters so the normalizer uses the default ones

## Version v6.4.1 (released 2024-10-15)

- fix: exclude unknown fields when updating awards with subjects
- fix: revert generic writer and define OpenAIRE awards writer logic

## Version v6.4.0 (released 2024-10-15)

- jobs: add import awards OpenAIRE; Update CORDIS
- awards: rollback to use the 2nd part of funding stream as program

## Version v6.3.1 (released 2024-10-11)

- jobs: pass since as string to task

## Version v6.3.0 (released 2024-10-11)

- awards: get program from CORDIS
- fix: add 'en' title if missing ROR
- fix: since not passed to args
- jobs: add process funders job

## Version v6.2.1 (released 2024-10-10)

- webpack: bump react-searchkit due to axios upgrade

## Version v6.2.0 (released 2024-10-10)

- tests: update axios version (needed only for local js tests)

## Version v6.1.0 (released 2024-10-10)

- jobs: define invenio job wrapper for ROR affiliation data stream
- awards: remove subj props from jsonschema

## Version v6.0.0 (released 2024-10-03)

- datastreams: writers: add option to not insert
- subjects: added euroscivoc datastream
- affiliations: OpenAIRE transformer and writer adding PIC identifier
- awards: added subjects and participating organizations from CORDIS datastreams
- names: add permission check to names search

## Version v5.1.0 (released 2024-09-25)

- funders: tune search boost for acronyms
  - Add and `acronym.keyword` field to the funders mapping.
  - Apply to funders the same field boosting as in affiliations.

## Version v5.0.3 (released 2024-09-06)

- services: skip index rebuilding

## Version v5.0.2 (released 2024-08-28)

- ror: use datePublished as fallback date for dataset timestamp

## Version v5.0.1 (released 2024-08-27)

- mapping: fix normalizer

## Version v5.0.0 (released 2024-08-22)

- affiliations: dd analyzers and filters to improve results when searching affiliations

## Version v4.4.0 (released 2024-08-09)

- services: use and adjust vnd.inveniordm.v1+json http accept header

## Version v4.3.0 (released 2024-08-05)

- names: make names_exclude_regex configurable
- names: validate entry full names
- names: add orcid public data sync

## Version v4.2.0 (released 2024-07-24)

- ror: check last update; use ld+json for metadata (#367)
- tasks: remove import funders task
- funders: add and export custom transformer
- affiliations: add and export custom transformer
- datastreams: implement asynchronous writer

## Version v4.1.1 (released 2024-07-15)

- installation: use invenio-oaipmh-scythe from PyPI

## Version v4.1.0 (released 2024-07-15)

- readers: make OAI-PMH an optional extra
- schema: add administration UI attributes
- ror: fix duplicate acronymns and aliases
- affiliations: fix title search
- datastreams: have yaml writer output utf8
- datastreams: add configs for funders and affiliations
- affiliations: add datastreams
- datastreams: move ror transformer to common
- vocabulary-types: services, resources, and administration UI (#310)
- config: add OpenAIRE mapping for "Latvian Council of Science"
- funders: fix country name display (#343)
- Initial implementation of OAIPMHReader (#329)
- global: add "tags" field to all vocabularies

## Version 4.0.0 (released 2024-06-04)

- datastreams: implement factories for generating vocabulary configurations
- datastreams: added ROR HTTP reader
- funders: use ROR v2 dump instead of v1
- datastreams: added celery task for funders using ROR HTTP reader
- datastreams: add OpenAIRE Project HTTP Reader
- datastreams: fix OpenAIRE graph dataset parsing
- installation: upgrade invenio-records-resources

## Version 3.4.0 (released 2024-04-19)

- templates: add subject fields UI template (#303)

## Version 3.3.0 (released 2024-04-16)

- assets: add overridable awards and funding

## Version 3.2.0 (released 2024-03-22)

- funding: add country and ror to funder search results
- init: move record_once to finalize_app (removes deprecation on `before_first_request`)
- installation: upgrade invenio-app


## Version 3.1.0 (released 2024-03-05)

- custom_fields: added subject field
- custom_fields: add pid_field to custom fields
- mappings: change "dynamic" values to string
- ci: upgrade tests matrix
- bumps react-invenio-forms

## Version 3.0.0 (released 2024-01-30)

- installation: bump invenio-records-resources

## Version 2.4.0 (2023-12-07)

- schema: add validation for affiliations
- mappings: add a text subfield for award acronyms
- config: add new TWCF funder

## Version 2.3.1 (2023-11-01)

- contrib: add affiliation suggestion by id

## Version 2.3.0 (2023-10-25)

- contrib: allow search funders by id
- contrib: funders and awards fix TransportError in OS caused by suggestion search in too many fields

## Version 2.2.4 (2023-10-19)

- search: decrease number of searching fields

## Version 2.2.3 (2023-10-08)

- contrib: fix `name` serialization for the Names vocabulary.

## Version 2.2.2 (2023-10-06)

- alembic rcp: set explicit dependency on pidstore create table

## Version 2.2.1 (2023-10-02)

- facets: change caching strategy by caching each vocabulary by id. Replace
  lru_cache with invenio-cache to ensure that cache expiration uses a TTL that
  is correctly computed.

## Version 2.2.0 (2023-09-19)

- facets: implement in-memory cache

## Version 2.1.1 (2023-09-19)

- funding: fixed accessiblity issues

## Version 2.1.0 (2023-09-15)

- custom_fields: allow to pass schema to the VocabularyCF
- affiliations: add facet labels

## Version 2.0.0 (2023-09-14)

- contrib-awards: add "program" to schema fields
- global: switch names and affiliations to model PID field
- ci: update matrix
- awards: add "program" field
- config: update awards funders mapping
- service: add sort option to load vocabs

## Version 1.6.0 (2023-09-12)

- awards: add acronym to schema

## Version 1.5.1 (2023-07-07)

- fix string type columns for mysql

## Version 1.5.0 (2023-04-25)

- upgrade invenio-records-resources

## Version 1.4.0 (2023-04-20)

- upgrade invenio-records-resources

## Version 1.3.0 (2023-04-20)

- add UI deposit contrib components

## Version 1.2.0 (2023-03-24)

- bump invenio-records-resources to v2.0.0

## Version 1.1.0 (released 2023-03-02)

- serializers: deprecate marshamllow JSON
- mappings: add dynamic template for i18n titles and descriptions
- remove deprecated flask-babelex dependency and imports

## Version 1.0.4 (released 2023-01-20)

- funders: Add ROR to identifiers for all funders in datastream
- facets: add not found facet exception (when facet is configured but not provided in setup)
- facets: handle non existing vocabulary type

## Version 1.0.3 (released 2022-11-25)

- Add i18n translations.

## Version 1.0.2 (released 2022-11-14)

- Fix missing field_args in VocabularyCF

## Version 1.0.1 (released 2022-11-14)

- Allow kwargs in VocabularyCF

## Version 1.0.0 (released 2022-11-04)

- Bump invenio-records-resources

## Version 0.1.5 (released 2020-12-11)

- Bug fixes in contrib vocabulary

## Version 0.1.4 (released 2020-12-11)

- Add subjects vocabulary

## Version 0.1.3 (released 2020-12-11)

- Include csv vocabularies data

## Version 0.1.2 (released 2020-12-11)

- CI changes

## Version 0.1.1 (released 2020-12-11)

- Add vocabulary import command

## Version 0.1.0 (released 2020-12-08)

- Initial public release.
