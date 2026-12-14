---
this_file: CHANGELOG.md
---

# Changelog

## 2026-10-04: Qt glossary matching and curated phrase books

- Match canonical terms when Qt labels append a shortcut such as `(&G)` or
  `（&G）`, including suffixes before an ellipsis or colon. Preserve escaped
  ampersands and ordinary parenthesized text.
- Document that QPH export replaces its destination: reconcile team edits into
  the source TMX before rebuilding a curated phrase book.

## 2026-10-02: Apple directory-to-TMX conversion

- Accept `tm lproj2tmx --input DIR --output DIR` for Apple app bundles and
  extracted glossaries, retaining the legacy `--app` and positional arguments.
  Discover nested `.lproj` string resources in deterministic path order.

## 2026-10-01: issue 305 master matching terms

Updated the terminology and language-portrait chapters to use Swatka,
Casamentero and Accordeur. Added the action/state/participle/adjective/noun
families, grammatical rules and naming reasons. Search matching, literal
compatible, German terminology and the generic matching algorithms are unchanged.
Verification: all 94 Markdown files pass the prose checks and the isolated
strict documentation build passes. Reviewed src, tests, examples and documentation: the product-specific obsolete
names were in these two chapters; fallback examples remain valid.

## 2026-09-30: German UI review preferences

Integrated the supplied German catalog diff: 547 translation changes after
excluding XML and location churn. German guidance now covers compact hinzu,
the synchron family and Synchronsprecher, weight/thickness/stem distinctions,
readable tool/window compounds, contextual omissions and separator wordplay.
Regenerated German terminology outputs with existing review statuses intact.
Apparent typos and partial plural edits remain evidence, not general rules.
The writing guide retains the complete before/after ledger and review scope in
`dev/german-ui-2026-09-30/`. No application catalog or dependency was changed
by this task.

Verification: 27 writing-guide tests, four skill tests, both strict site builds,
and direct TMX/table/QPH parity checks. Runtime UI review is not claimed.

## Unreleased

- Build the documentation with fly-january 0.4.0 or later (remote theme assets).

- Build the documentation with fly-january 0.3.0 or later.

- PyPI Trusted Publishing runs through `release.yml` (`949bc89`). The owner must keep the trusted publisher for project `vexy-localizzy` configured for repository `vexyart/vexy-localizzy`, workflow `release.yml`, environment `pypi`. PyPI’s 1.1.2 wheel and sdist attestations confirm this mapping.

- PyPI supplies abersetz 1.1.1 for the translation extra, verified by installing Localizzy 1.1.2 in a clean Python 3.12 tool environment.

- Verified the published translation, sources and review extras together: `doctor`, memory-only translation (one memory hit), QA (eight units), Qt scan (one UI file) and the reviewer (eight units over HTTP).

- Site now uses the fly-january 0.2.1 theme (chrome: none).

### 2026-10-01: Limits found while drafting new languages

- **Editorial review.** `localizzy editorial review --glossary-status` picks the
  glossary term statuses sent with a batch (comma-separated, default
  `approved,do-not-translate`), as in `translate` and `translate_json`. A new
  language whose glossary holds only `proposed` terms no longer needs a copy
  with rewritten statuses. A changed selection reviews again the batches whose
  terms it changes. Fire no longer offers `-g` for `--glossary-memory` on this
  command, because two flags now start with that letter.
- **Term hits.** When `localizzy translate` fills a message that is exactly a
  glossary term, a label that starts with a capital letter now capitalizes a
  lowercase target whatever the case of the term's English source: "Remove
  overlap" takes "Удалить наложение" from the dictionary form "удалить
  наложение". Before, this happened only when the English term was lowercase.
  Three cases changed the other way and now keep the glossary spelling: a
  do-not-translate or untranslatable term, a target that starts with a digit,
  quote or bracket, and a label whose first character is not a letter. Scripts
  without case are untouched; Turkish and Azerbaijani `i` becomes `İ`, Dutch
  `ij` becomes `IJ`. `localizzy upgrade` writes term hits as before.
- **Plural forms and `%n`.** `PH-MISMATCH` is form-aware for Qt numerus
  messages. A form that exactly one count selects may spell its number out and
  omit `%n` or `%Ln`: Arabic zero, one and two, and the singular of a language
  whose rule is n == 1 ("One file" beside "%n files"), as in Qt's own
  catalogs. A form that covers several counts must keep it (every Russian form,
  the French singular that also serves zero, the single form of Japanese), and
  every other placeholder is still required. The rule holds in `localizzy qa`,
  in the acceptance of engine output (`translate`, `upgrade`), of memory hits
  and kept translations (`translate`), in the reviewer's edit checks, and in
  the shape guard of `editorial apply`. `formats.qt_numerus` gained Qt's selection rules
  (`form_index`, `single_number_forms`). The rule only accepts more, so cache
  validation identities are unchanged and cached translations stay valid. A
  catalog that omitted `%n` in such a form used to fail QA and now passes.
- **`translate_json`.** Three changes, with the contract unchanged (exit 1 and
  OUT untouched until every item is translated; resume by key):
  - A text that several keys share is requested once and written under every
    key; the sidecar still lists every key. A new key whose text is already
    translated is filled without a request. With `--titles`, an item is its
    title plus its text. The summary reports `reused`.
  - Every item of a failed batch is now retried on its own in the same run:
    alone, then paragraph by paragraph (split at blank lines, a `<pre>` block
    kept verbatim), then with its markup masked as numbered tokens such as
    `[[1]]`, which must each come back exactly once. The reassembled item
    passes the same checks. This is the default; `--norescue` restores the
    earlier behaviour. The sidecar records the `path` of each item (`whole`,
    `paragraphs`, `masked`) and the summary reports `rescued`. A run now makes
    more requests for an item that fails, and finishes files that used to
    need several runs or never finished.
  - `--fallback-models b,c`, as in `localizzy translate`: the next model is
    tried when a request fails or its answer is rejected. The sidecar records
    `fallback_models`, and each item names the model that answered.

### 2026-10-01: Qt tooling, project file, editorial review, QA layers

The toolkit absorbs the Qt and project tooling that used to sit in a separate
project layer. Nothing here names a product; a project supplies its paths in
`localizzy.toml`.

- **Project file.** `localizzy init` writes `localizzy.toml` (catalog layout,
  memories, per-language tags, engine settings, Qt sources). `localizzy project upgrade|translate|build_ui CODE` run the general commands with paths resolved
  from it. Unknown keys are an error; a configured memory that is missing is
  reported, and `build_ui` refuses to run without its glossary memories.
- **Qt.** `localizzy qt scan` audits C++ and `.ui` sources with twelve rules
  (`QT-CTX-001` to `QT-CLANG-012`), a heuristic engine and a libclang engine
  (`clang` extra, `--compile-commands`), table/JSON/SARIF output and a coverage
  gate. New detectors: `QT-NS-004` (namespaced `Q_DECLARE_TR_FUNCTIONS`) and
  `QT-NOOP-008` (`QT_TR_NOOP` outside a class). The clang engine never reports
  an unparsed file as clean: it emits `QT-CLANG-012` and falls back to the
  heuristic findings. `qt extract` and `qt release` wrap `lupdate` and
  `lrelease` with timeouts. `qt extract` keeps translations of strings that
  left the source (`--no-obsolete` drops them), works on copies and replaces
  the catalogs only after `lupdate` succeeded; `qt applang` lists the UI languages compiled into
  a macOS Qt app, launches it in one, and writes `.command` launchers.
- **QA.** `localizzy qa --plural-forms auto` derives the required native forms
  from the target language. `--layers pofilter,qe,judge` adds Translate
  Toolkit's battery (`pofilter` extra), COMET quality estimation and an MQM
  judge behind an OpenAI-compatible endpoint. `--format table|json|sarif --out`; SARIF results carry the catalog as location. Exit 1 blocking
  findings, 2 usage, 3 missing optional dependency.
- **Pseudo-localization.** `localizzy pseudo CATALOG OUT` (accent, bracket,
  rtl). `%L1`, `%Ln`, printf tokens, entities and `&&` are now protected.
- **Editorial review.** `localizzy editorial review` asks a model to review an
  already translated catalog or flat JSON file and appends proposals to a
  candidates file; `editorial apply` applies accepted ones with staleness and
  shape guards and writes an exact ledger. Duplicate candidate ids are refused;
  skipped plural lists and vanished units are counted and listed.
- **Catalog utilities.** `localizzy diff OLD NEW`, `shard split|merge`,
  `translate_json` (flat JSON and titles files, with QA, sidecar and resume by
  key), `tm glossary_json`, `tm lookup` (every exact source match of a catalog
  in `<lang>-*.tmx` memories, as JSON and a filterable page).
- **Review.** `localizzy review catalog.ts` imports a `.ts` or `.json` catalog
  into a resumable `CATALOG.review/` workspace with `.ui` previews
  (`--workspace`, `--ui-files`, `--open-browser`); the source is never edited.
- **Vocabulary.** `localizzy vocab stats|list|validate|export|compare` over a
  keyed multilingual corpus; `--flat` export and `compare` make it a golden set
  for benchmarks. An example corpus ships in `examples/vocabulary/`.
- **Environment.** `localizzy doctor` reports tools and extras. New extras:
  `clang`, `pofilter`.
- **Fixed.** `pofilter` was invoked with one comma-joined `-t` value, which it
  rejects; the layer now passes one `-t` per test and raises on failure.
  The libclang pass reported every literal `tr("…")` as non-literal (the
  literal is wrapped in an implicit conversion node) and crashed on headers.
  `atomic_write` keeps the destination's file mode.
- **Changed.** XLIFF context types are written as `x-localizzy-context` and
  `x-localizzy-disambiguation`; the earlier `x-fl10n-*` names still load. The
  default `origin_format` of a catalog is `localizzy`; `fl10n` still loads.
  `src_docs/deploy.sh` requires `VEXY_LOCALIZZY_PAGES`. Book chapters no longer
  cite private repository paths; scanner rule ids in the book are `QT-…`.
- **Safety.** A command whose output path resolves to one of its inputs is
  refused. A missing or malformed input file prints one line and exits 2;
  Ctrl+C exits 130. `project upgrade` may be rerun on the same inputs.
- **Not carried over.** The tier-routed translation path with per-provider
  SDK calls is retired; memory-first `translate` replaces it.

### 2026-10-01: TMX to HTML

- `localizzy tm tmx2html input.tmx output.html [--target xx] [--title ...]`
  renders a two-language TMX as one self-contained page: streamed units,
  embedded JSON, text search, a filter per `x-*` property with few values,
  unit and segment notes, click-to-copy on source and target, dark mode.
  Units missing either language are skipped and counted; the output is
  written atomically. Module `memory/tmx_html.py`, tests in
  `tests/memory/test_tmx_html.py`.

### 2026-09-30: stale English catalogs during source-fix apply

- A correction whose new wording already sits in the source (the catalog was
  not regenerated after an earlier edit) no longer aborts apply. The source is
  left alone and the catalogs are updated, so the rebuild keeps foreign
  translations attached as `oldsource` drafts. When the catalogs already hold
  the corrected message too, the stale original is marked `vanished` in every
  catalog instead of raising a key collision. The result reports
  `already_in_source`.
- The catalog rebuild now retires a message when every source file it cites
  was extracted and Qt no longer finds it, keeping the text as `vanished`.
  Messages citing missing or unreadable files are still retained.
- `source-fix apply --rebuild` refreshes catalogs, mirror and snapshot from the
  current sources even without finished corrections.
- Identities that Qt lupdate cannot find at all are now listed together with
  their catalog locations and a hint to regenerate the English catalog and
  re-run prepare, instead of failing on the first tuple.

### 2026-09-29: visible source correction progress

- Source-fix commands explain their intent before work, report each catalog and
  elapsed time, and emit a heartbeat during slow stages. Library calls remain silent.
- Ctrl+C exits cleanly with status 130 and reports the actual write/rollback state.
- The application-side wrapper script requires an explicit prepare, preview or apply operation;
  no arguments shows help. Preview always enforces dry-run.

### 2026-09-29: English source corrections through Qt Linguist

- Added `localizzy source-fix prepare` and `apply`, including preview diffs and
  counts of unfinished edits. A separate editing TS and hash snapshot protect
  drafts and detect stale source files. Preparation never overwrites either.
- Apply verifies current Qt message identities with `lupdate`, then uses the
  published C++ grammar and XML byte offsets to change source literals. Matching
  sibling TS messages receive the new source and oldsource; foreign translations
  survive marked unfinished. Applied mirror entries reset for repeatable runs.
- Rebuilds all runtime catalogs with native Qt against a staged source overlay,
  then reconstructs the mirror and snapshot from the new baseline. Preserves
  existing translation text, approvals and unextracted entries.
- Preserves file modes, drafts and concatenation comments;
  stages the complete batch and rolls back handled write failures. Rejects
  ambiguous/shared matches, collisions, changed placeholders and edited plurals.
  Missing and external sources stay visible in preparation but cannot be edited.
- Added the tree-sitter-cpp dependency, source-correction documentation, generated
  CLI help and regression tests, including native Qt extraction and rollback.

### 2026-09-29: Qt phrase book export

- Added `localizzy tm tmx2qph INPUT OUTPUT --target LANG` using the existing
  TMX reader and lxml. Preserves literal text, order, identical translations,
  notes and review status; writes Qt language attributes and the QPH doctype.
  Rejects missing, ambiguous, empty and inline-marked segments before replacing
  output. Includes nine regression tests and generated CLI documentation.

### 2026-09-29: fallback original term and the localization book

- Glossary memory: a unit may carry `x-fallback`, the fallback original term
  (a plain English phrase such as *main stroke* for *stem*). `Term.fallback`
  and `Term.hint`: a translatable term with an empty target and a fallback is
  sent to the engine as `(translate the plain phrase: …)`; a term with a target
  is sent as before. Test in `tests/memory/test_glossary.py`; `docs/memories.md`
  documents the property.
- Documentation site: `src_docs/` (ProperDocs + MaterialX over MkDocs, tooling
  in `src_docs/tooling/python`, `src_docs/build.sh`) with a seven-part,
  seventy-chapter book on software localization under `src_docs/md/`, built
  into `docs/fl1992mk/`.
- Package documentation moved from `docs/*.md` and `docs/design/` into the
  site as Part 8, `src_docs/md/8-toolkit/` (screenshots under
  `src_docs/md/assets/review/`); `docs/` now holds only the built site in
  `fl1992mk/`. `scripts/gen_cli_docs.py` and `tests/test_docs_cli.py` follow
  the new path. Chapter source lists link to the published pages of the
  FontLab writing styleguide (fontlab.dev) and to the toolkit pages; the home
  page, the toolkit index, the memories and translation pages and the README
  link to the styleguide and to abersetz (code.twardoch.com/abersetz).

### 2026-09-28: review fixes

Fixes for the issue 145 code review. Each finding has a regression test.

- **L1** (critical). Memory language matching rejects a variant in another
  script (zh-Hans for zh_TW, sr-Latn for sr_Cyrl), any pt-BR/pt-PT cross, and
  any variant further than `tag_distance` 4 (es-ES for es_MX, en for en_GB).
  This now applies when the memory has only one variant of the language too.
  Otherwise `--memory-lang` is required. The source side stays lenient. Bare
  `pt` in a memory counts as Brazilian.
- **L2** (critical). `build-ui` tags its output with the catalog language (or
  `lang`), never the exclusion glossary's language. The glossary is loaded for
  that tag with the normal matching rules and only decides exclusions.
- **L3**. Upgrade takes the plural count from the target's Qt rule and uses
  FRESH's slot count only for languages Qt does not know. When a port would
  still drop reviewed forms, the APPROVED message is reserved, not consumed,
  so RETIRED keeps it whole.
- **L4**. An upgraded message counts as filled only when every `numerusform`
  and `lengthvariant` has text, so a plural with an empty form keeps exit 1.
- **L5**. `--relocated-finished` keeps APPROVED's own state. It no longer
  promotes an unfinished translation to finished.
- **L6**. `translate` derives its placeholder QA from the catalog format
  (`qa.formats.format_policy`). PO uses per-entry flags: `c-format` (printf
  through msgfmt), `python-brace-format` and `qt-format`. Unflagged PO entries
  get no placeholder check, following gettext. i18next uses `{{name}}`,
  Android uses printf for strings with a conversion, and XLIFF/TMX use the
  style detected per unit. TS keeps Qt. `TextPolicy` gains `unit_styles`, which
  serializes only as a digest, so TS cache identities are unchanged.
  `check_text` supports the `i18next` style.
- **L7**. `translate --nokeep-existing` (and `keep_existing=False`) is refused
  without an engine, or when the output is the input catalog.
- **L8**. `build-ui` excludes a source only when the term tier would really
  fill it: a plain message that `Glossary.whole_match` finds and whose term
  rendering passes the blocking QA. `&Kerning`, `Kerning %1` and plural
  messages stay in the project memory.
- **L9**. The legacy tag normaliser keeps script subtags (`sr-Latn`) and
  numeric regions (`es-419`), writes European Portuguese as `pt-PT`, and maps
  Apple `pt.lproj` and `Portuguese.lproj` to `pt-BR`. Two po2tmx goldens were
  updated because their inputs exercise this; the golden README records it.
- **L18**. Glossary term hits default to unfinished in `translate` and `upgrade` (`--finish-on id,context`, regression tests in `3cbf3aa`).
- **L19**. A glossary TU with an unknown `x-status` such as `deprecated` is
  excluded instead of aborting the whole glossary load.
- **L20**. `build-ui` writes `x-numerus-form` for one-form plurals (zh, ja,
  ko), so such messages match their own reviewed translation.
- **L21**. `translate` exits 1 for `ready: false`, including a kept target that fails QA (CLI regression in `8c7fb01`).
- **L22**. The Qt numerus table gives Norwegian `no` two forms and Serbian `sr@latin` three by stripping Qt’s `@modifier` (regression tests in `53bd31b`).

### 2026-09-28: module consolidation

- Top-level modules moved into subpackages. The top level keeps only the
  shared model and primitives (`catalog`, `locales`, `json_values`,
  `json_sequence`, `xmlio`, `conversion`, `inventory`).
  - `qa/`: `qa` → `qa.text` (the package re-exports `TextPolicy`,
    `check_text`, `validate_batch`), `qa_<name>` → `qa.<name>`.
  - `translate/`: `abersetz_transport`, `openai_transport`, `provider_errors`,
    `frozen_contexts`; `translation_types|cache|store` → `types|cache|store`;
    `catalog_translation` → `catalog`, `catalog_translation_inputs|batches|types`
    → `inputs|batches|catalog_types`. The package exports resolve lazily.
  - `memory/`: `tmx` → `tmx_read`, `tmx_writer` → `tmx_write`,
    `tmx_names` → `names`.
  - `cli/`: `cli` → `cli/__init__`, `cli_args|translate|upgrade|tm` →
    `cli._args|translate|upgrade|tm`. The command tree is unchanged.
  - `extract/`: `source_extraction` → `extract.single`, plus the
    `*_resources` parsers and `legacy_pairs`.
  - `review/`: `review_<name>` → `review.<name>`; the built frontend moved from
    `review_web/` to `review/web/` (`review.server.WEB_ROOT`).
  - `corpus/`: `corpus` → `corpus.store`, `corpus_identity|schema` →
    `corpus.identity|schema`, plus importer, exporter, export lineage and
    selection, lineage validation, migrations, snapshots, source store and
    policy, unit writer.
  - `experimental/`: the research code (`classification*`, `distillation*`,
    `embeddings`, `embedding_search`, `embedding_store`, `clustering`,
    `retrieval`). It is not part of the supported CLI.
- **Deprecated aliases.** Every research module and every old path a consumer
  imports stays importable at its old name. The old name is the same module
  object as the new one and emits a `DeprecationWarning`. The research
  aliases exist for the live classification run's private driver scripts;
  delete them once that run is sealed. Delete the consumer aliases once that consumer
  imports the new paths.
- `scripts/move_modules.py` performs the moves and import rewrites
  (idempotent, `--dry-run`, `--consumer DIR` for other repositories).
- `vexy_localizzy.corpus` is now a package; it re-exports `Corpus` lazily, so
  `from vexy_localizzy.corpus import Corpus` keeps working. Likewise
  `vexy_localizzy.qa` re-exports everything the old `qa.py` defined.
- `review.server.WEB_ROOT` names the shipped frontend. Code that built the path
  from `review_server.__file__` and `review_web` must use it instead.

### 2026-09-28: README and docs

- README rewritten as an outline (under 200 lines): layering, install extras,
  six commands with one example each, memories, guarantees, API pointers, docs
  index. Its examples are run by `tests/test_readme_examples.py`.
- New `docs/formats.md` (catalog adapters) and `docs/corpus.md` (voting corpus),
  holding the prose the README used to carry. Research prose moved into the
  classification, retrieval and distillation docs.
- New `docs/cli.md`, generated from `localizzy … --help` by
  `scripts/gen_cli_docs.py`; `tests/test_docs_cli.py` fails when it is stale.
- `docs/extraction.md` uses `localizzy tm extract` (formerly `localizzy extract`) and documents the legacy tree converters. `docs/memories.md` and
  `docs/upgrade.md` show the wired `localizzy translate` and `localizzy upgrade`.
- DEPENDENCIES: abersetz `>=1.1,<2` from a local editable path source until 1.1
  is on PyPI, the public single-attempt engine call, and the source of the Qt
  numerus table.

### 2026-09-28: TS upgrade

- Add `vexy_localizzy.upgrade`. `upgrade_ts(fresh, approved, ...)` ports
  APPROVED translations onto FRESH lupdate output. It returns NEW bytes,
  RETIRED bytes and an `UpgradeReport` (`localizzy-upgrade/1`).
  `upgrade(...)` writes the three files atomically, and only when both
  invariants hold.
- Ten tiers run as global passes: exact, shape_changed, plural_count_changed,
  memory id/context, relocated, fuzzy_exact_loose, fuzzy_similar, memory
  term/source, machine, pending/untranslated. Tier 9 reuses `translate_catalog`
  with batch-relevant glossary terms. `shape_changed` sends APPROVED's text as
  an example.
- NEW is FRESH's bytes with only changed messages spliced in through
  `ts_splice`. `upgrade_ts(X, X)` is byte-identical on both FontLab German
  catalogs.
- Element ownership: FRESH owns locations, source, comment and extracomment.
  APPROVED's whole `<translation>` is copied. translatorcomment, userdata and
  extra-\* are carried when FRESH lacks them. oldsource and oldcomment are
  written for relocated and fuzzy ports.
- RETIRED resolves relative locations to absolute ones using Qt's reader rule.
  The result matches `lconvert -locations absolute` on 10,587 real messages.
- Add `cli_upgrade.upgrade`, ready for Fire but not yet wired into `cli.py`.
  Exit codes: 0 all filled, 1 empty messages remain, 2 usage, 3 missing
  translation extra.
- Docs: `docs/upgrade.md`. Tests: `tests/upgrade` (60 tests) with synthetic
  fixtures in `tests/fixtures/upgrade`.

### 2026-09-28: translate with memories

- Add `vexy_localizzy.translate` (`run`, `engine`, `context`). `translate_file`
  fills a catalog in this order: kept existing targets, direct-memory and
  glossary hits, then the engine. It writes the output catalog and a JSON
  report (`localizzy-translate/1`, default `OUT.localizzy.json`) with each
  message's origin, match class, memory TU ids, glossary terms and models.
- Memory precedence is `id` > `context` > `term` > `source`. Every hit passes a
  placeholder, markup and accelerator QA gate first. A failing hit gives a
  `MEMORY-QA-REJECT` finding and falls through to the next candidate or to the
  engine. A glossary term's first letter is capitalized when the UI label's is.
- A catalog already in the target language keeps its complete translations
  (`kept`); `de` matches a `de_DE` catalog. An existing target that fails QA or
  is only partly filled is left byte-for-byte unchanged, with a `KEPT-QA-FAIL`
  or `KEPT-INCOMPLETE` finding. Memory-only on the German FontLab catalog with
  keep-existing reproduces the input bytes exactly.
- `catalog_translation_types.Prefill` and the `memory`/`kept` dispositions are
  new. `translate_catalog(..., prefilled=...)` accepts prefilled units and
  `cache=None`, which calls no provider and leaves the rest pending. Existing
  callers are unaffected. `prepare_units` takes `prefilled` as a keyword.
- `translate.engine.open_cache` wires `abersetz_transport.translate_batch` into
  `TranslationCache` with ordered model fallbacks. `engine_identity` is
  `TRANSPORT_ID` plus the temperature.
- New Fire-ready `cli_translate.translate` and `cli_args.csv_paths`/`csv_strings`.
  Exit codes: 0 done, 1 pending units remain, 2 usage or configuration error,
  3 the `translation` extra is missing. `--provenance=extra` writes
  `<extra-localizzy-origin>` into TS messages; the default writes the sidecar only.

### 2026-09-28: legacy converters moved in

- Add `vexy_localizzy.extract`, ported from earlier standalone converter scripts. The
  ports cover `ts2tmx`, `po2tmx`, `lproj` (lproj2tmx), `adobe` (adobe2tmx),
  `oss` (oss2tmx) and `names.normalize_folder` (tmxnorm). They share
  `legacy_lang` (region shortening, filename guessing, XML-illegal character
  stripping), `walk.plan_jobs` and the `legacy_tmx.write_tmx` row writer. Each
  `main` became `run(...) -> dict` with its old parameters and defaults. Output
  goes through loguru and the returned dict, so `rich` is no longer used. Failed
  files still raise `SystemExit`.
- `oss2tmx` reads its app registry from the packaged `extract/oss_apps.toml`.
  `registry=` replaces it, `output` is required, and `Repo`/`App` are pydantic
  models. `norm` has no default folder.
- Add `cli_tm.TM_COMMANDS` for the `localizzy tm` group. It holds the six
  converters plus the strict `extract`, and imports each converter on first call.
- The TMX headers are unchanged. ts2tmx and oss2tmx still write
  `creationtool="po2tmx"` and `o-tmf="gettext"`, because they shared po2tmx's writer.
- Golden parity tests compare parsed records against outputs of the old scripts
  on synthetic inputs, in `tests/fixtures/legacy_golden`. The earlier
  `test_legacy_*` suites were ported to `tests/extract/`.

### 2026-09-28: TS splice writer

- Add `formats/ts_splice.py`. `message_spans` tokenizes `<message>` elements as
  byte spans, skipping comments, CDATA, processing instructions and the DOCTYPE.
  `check_spans` parses every span and compares its exclusive C14N with the lxml
  message. Any disagreement raises `ValueError`; there is no silent fallback.
- `detect_style` records the declaration line, newline, indent unit, which empty
  tags are written expanded (`<location …></location>`), and whether text uses
  `&apos;`, `&quot;` or `&#32;` before a newline. `render_message` reproduces
  every unedited message of the four FontLab catalogs byte for byte.
- `ts.dump` on a retained document now re-renders only the edited messages and
  splices them into the original bytes. A `language` change rewrites only the
  `<TS>` start tag. New elements, such as an added `<translation>`, get their
  neighbours' indentation; existing whitespace is never re-laid-out. The
  unchanged-returns-raw path and the post-write `load_bytes` check remain.
- Appending one character to one translation in the 10,587-message German
  catalog now gives a 5-line `diff -U0`, down from 38,139 lines.
- No existing test pinned the old re-serialized bytes, so no assertion changed.
  Behaviour change: editing a retained TS document that is not in an
  ASCII-compatible encoding (for example UTF-16) now fails the span check
  instead of being re-serialized. Unchanged documents still write raw bytes
  without tokenizing.
- New whitespace goes only into layout containers: the message itself, and a
  `translation` or `numerusform` holding only `numerusform`/`lengthvariant`
  children. Text made of `<byte>` elements is never indented.

### 2026-09-28: memory loaders

- Add `vexy_localizzy.memory`. `select_language` maps catalog locales to a
  memory's TUV language (`de_DE`→`de`, `es_MX`→`es-419`) and refuses ties.

- `DirectMemory` does verbatim lookups (NFC, CRLF→LF only) with `id`, `context`
  and `source` match classes, native Qt plural shapes, first-file precedence and
  info findings (`MEMORY-CONFLICT`, `MEMORY-PLURAL-SHAPE`). `lookup_text` serves
  callers without a catalog unit.

- `Glossary` filters core terms by `x-status`, maps do-not-translate terms to
  themselves, selects prompt terms at word boundaries and returns them in a
  deterministic order.

- `tmx.Unit` and `tmx.Segment` now keep their direct `<note>` texts (additive).

- Accept a single JSON code block around a distillation vote, preserving raw
  cached responses and all strict selection, identity and byte-budget checks.

- Add paired keyed JSON extraction with typed paths, explicit locale selection,
  provenance and unmatched-key reporting, without application text filters.

- Share strict JSON string projection and path encoding; reject duplicate keys
  and invalid Unicode before returning extracted pairs.

- Add multilingual Apple `.loctable` extraction with explicit raw table selection,
  independent output language tags, compact provenance and unmatched-key reporting.

- Share ordered loctable reading without guessing locale aliases or Base fallback.

- Add shared Mozilla properties/DTD projections through moz.l10n 0.14.2 and
  paired extraction via `dtd` and explicit `mozilla-properties` formats.

- Preserve DTD references, omit commented declarations/includes, decode properties
  escapes and continuations, and reject unparsed input before returning pairs.

- Add Java-style properties extraction and paired `.properties` support in
  `localizzy extract`, using published javaproperties 0.8.2.

- Preserve escapes, surrogate pairs, continued lines, duplicate keys and trailing
  whitespace; reject malformed Unicode escapes before returning resource pairs.

- Add the installed `localizzy extract` command for TS/PO and explicitly paired
  Apple/Fluent resources, with provenance and unmatched-key reporting.

- Preserve regional locale tags; reject input/output aliases and invalid XML
  before atomic publication. Plural fallback requires actual projected variants.

- Add shared Fluent resource projections using the published syntax parser; retain
  ordered message/term/attribute keys and historical selector/whitespace behavior.

- Reject malformed Fluent entries and bound selector Cartesian expansion.

- Add shared Apple resource reading with the optional published OpenStep parser;
  preserve duplicate keys, quoted comment markers, Unicode and plural categories.

- Reject malformed text instead of silently returning partial or corrupted values.

- Add shared legacy Qt/gettext source projections, preserving ordered eligibility,
  context, fuzzy handling and the explicit first/last plural selection policy.

- Reuse accepted fallback votes when resuming incomplete model panels after
  provider recovery. Resolve complete cached panels before making new requests,
  including overlapping fallback routes with distinct model identities.

- Extend cached partial assignments when fallback routes overlap, avoiding
  replacement requests while another panel slot remains unavailable.

- Add optional numbered rich-text component QA within ICU branches: retain IDs,
  multiplicity, ancestry, argument ownership and labels through plural expansion.

- Reject malformed component syntax and tags assembled across ICU boundaries;
  keep sibling reordering and the default non-component ICU policy compatible.

- Add optional ICU MessageFormat structural QA using the published MessageFormat
  parser, locale plural rules, and a bounded Python batch/cache validator bridge.

- Preserve nested argument contracts through plural expansion and selector
  reordering; reject duplicate cases/offsets and altered protected formatting.

- Normalize proxy error envelopes returned with HTTP success into provider
  cooldowns and immediate fallback for classification and translation. Preserve
  retry headers, structured reset times, cached votes and actual model identities.

- Add explicit Qt review preparation that fills missing plural positions while
  retaining existing translations, length variants and source metadata.

- Display Qt underscore locales and absent/unrecognized locale values without
  crashing the browser reviewer or changing the underlying catalog language tags.

- Reject null, list and scalar provider response envelopes before translation
  parsing, allowing bounded retries and configured fallback instead of aborting.

- Check blank targets against length limits and support an explicitly configured
  abersetz sampling temperature, with validation before provider requests.

- Reject invalid custom transport result types before recording classification
  attempts, preserving bounded retries, provider fallback and cached votes.

- Add literal-token compatibility findings for consumer migrations, preserving
  diagnostic fields while checking repeated tokens and complete Qt arguments.

- Add sealed frozen-context archives and complete translation preflight for
  handoff between incompatible embedding and translation environments. Preserve
  canonical glossary order, exact serialized batches and external provenance.

- Reject non-text ModelResponse content before classification attempt logging,
  preventing malformed proxy responses from aborting provider fallback in SQLite.

- Add filtered batched cosine retrieval and frozen, locale-specific RAG context
  using existing weighted winners, exact source bindings and compact provenance.

- Preserve inline TMX references and keep full occurrence lists outside prompts;
  include ordered reference provenance in abersetz transport identity version 2.

- Reject missing messages and non-text provider content before translation parsing,
  so malformed HTTP-success responses follow bounded retries and provider fallback.

- Add the packaged FastAPI/React browser reviewer with published quiht previews,
  native target forms, QA, provenance suggestions, search/filter, keyboard actions,
  conflict-safe saves, draft/approval states and native TS downloads.

- Protect unsaved navigation and in-flight approval reasons; preserve drafts on
  failed/stale submissions. Add responsive fit/percentage preview scaling, RTL,
  native input text and Qt `notr` handling in isolated sanitized previews.

- Include synthetic workspace generation, browser build sources and bundled licenses.

- Honor Google RetryInfo quota reset durations in the shared classifier and
  translation transports, preserving multi-day cooldowns through fallback/resume.

- Ignore malformed and boolean timing hints; retain existing header/proxy precedence.

- Add filesystem review storage with strict edits, expected revisions, draft and
  approval states, native-form QA, per-catalog locks and intent/completion journals.

- Reconcile interrupted saves by old/new hashes without replay; reject external
  conflicts, truncated journals and catalog/sidecar aliases before acquiring locks.

- Sync journal and replacement directory entries before recording completion.

- Add complete catalog batch orchestration, stable native-form addressing,
  explicit reviewed/invariant handling and per-message coverage/provider evidence.

- Prepare new Qt target locales with explicit plural rules and source metadata
  preservation; reject unsupported XML even in plural positions being removed.

- Bound enriched batches without truncation and propagate per-message length
  limits into provider validation while preserving old unconstrained cache keys.

- Apply catalog content policy before caching provider results, allowing bounded
  retries and ordered fallback when a stricter policy rejects a candidate.

- Preserve caller validation and isolate cache selections by additional policy;
  reject inconsistent reviewed variant aliases before rebuilding approved output.

- Add shared Qt/brace/printf content QA, structural HTML and mnemonic checks,
  and complete native plural/length-variant traversal with explicit locale rules.

- Reject empty visible markup, implicit brace index mixing and skipped native
  printf checks; retain unchanged/source-defect findings for review.

- Document the shared cache validator and correct the adapter callback order.

- Reject blank and non-string reported model identities so malformed provider
  responses take the bounded fallback path instead of becoming cached votes.

- Add strict translation-batch contracts, published abersetz integration and
  actual provider identity capture with bounded single-attempt transport.

- Add durable translation caching, ordered fallback/cooldowns, required content
  validation on cache hits and fresh responses, and atomic winning selections.

- Reject duplicate response fields, blank model identities, invalid timeouts and
  mutation by transport/validation callbacks before caching accepted results.

- Add bounded public classification scheduling, immutable run identity, sealed
  batch checkpoints and atomic completion after full evidence replay. Resume
  missing votes through existing provider fallback/cache handling.

- Allow oversized batch entries as untruncated singletons when the complete
  request still fits its budget; preserve earlier batch/cache boundaries.

- Prevent concurrent run writers with filelock; verify preflight payload hashes
  before dispatch/commit so changed inputs cannot poison resumable checkpoints.

- Add complete-run A/B export with input/decision reconciliation, consensus and
  rare-language replay, distinct model evidence and a sealed decision digest.

- Hold checked decisions and corpus text in consistent read snapshots; reject
  incomplete runs, swapped evidence and changed input before replacing output.
  Legacy unbound completion markers require producer reconciliation.

- Export source-ID subsets with the existing weighted winners and original raw
  lineage. Require an optional corpus snapshot, retain all selected target locales,
  and record source IDs plus a compact selection fingerprint.

- Stage selected IDs/scores on disk, include only used origins/families, and
  preserve previous outputs on invalid input or interrupted extraction.

- Bind frozen source selections to an ID/text/inline-XML map digest as well as
  source-file identity, rejecting stale IDs after a corpus is rebuilt in a
  different import order. Include the digest in newly prepared classifier inputs.

- Add resumable distillation passes with complete input reconciliation, immutable
  predecessor links, bounded chunk carry and protected retained representatives.

- Retain oversized/singleton entries without truncation or paid requests; preserve
  completed chunks through provider outages and interruption. Record full chunk
  votes, policy overrides, source IDs, vectors and multilingual coverage.

- Initialize pass schemas atomically; reject corrupted predecessor inputs and
  missing chunk evidence. Recompute stored policy decisions and bind final
  results to their latest chunk before reuse or complete publication.

- Share durable response routing between classification and subset selection:
  preserve completed votes, skip exhausted providers until recovery and require
  distinct verified model identities before approving a reduction.

- Add strict numbered subset selection with majority equivalence, similarity and
  rare-language coverage checks. Changed rarity refreshes model context; changed
  similarity thresholds reuse cached votes and recompute deterministic decisions.

- Add bounded MiniBatchKMeans partitions with immutable SQLite output, explicit
  source IDs, centers, distances, input checksums and reproducibility metadata.

- Add optional resumable uubed embedding storage with source IDs, explicit model
  and prompt identity, float32 encoding and checksums. Reuse committed batches on
  restart and reject changed source text, invalid vectors or mismatched spaces.

- Add bounded-memory cosine retrieval with ranks independent of batch size,
  including identical-vector ties in partial final batches.

- Add atomic streaming TMX output for extracted literal records, preserving
  repeated provenance properties and leaving destinations intact on failures.

- Port optional legacy TMX filename planning with population-based shortening,
  script preservation, collision reporting and explicit consumer territory aliases.
  Alias substitution does not alter private-use or extension subtags.

- Expose checked in-memory catalog conversion for consumer adapters; retain full
  literal ICU sentences when exporting to TS and report parsed metadata loss.

- Include the Python typing marker and accept string paths for canonical JSON IO.

- Handle gateway reset times inside error envelopes, prefer valid retry headers
  over body hints, and ignore overflowing reset values without interrupting fallback.

- Verify HTTP quota fallback and cache reopening with both header and body-only
  recovery times, preserving distinct provider identities and completed votes.

- Add catalog-level TMX conversion with explicit language selection, complete
  multilingual document preservation and scoped target edits.

- Preserve catalog-only metadata, plurals and length variants in documented TMX
  properties, isolated by source/target pair; keep untranslated target declarations.

- Enforce source inline codes when filling empty targets and refuse content edits
  that would invalidate exact-origin corpus lineage.

- Add i18next v4 nested/array resources, native plural groups and interpolation
  retention, with typed key paths and byte-scoped translation edits.

- Add explicit `source_format` selection for application JSON in the API/CLI;
  preserve canonical JSON detection and require acknowledged cross-format losses.

- Reject duplicate JSON keys, invalid paths and unrepresentable fresh plural keys
  before replacing outputs; preserve original non-string values and number precision.

- Add Android string/plural/array preservation, exact JSON round trips and scoped
  translation edits with Android quoting, whitespace and protected placeholders.

- Preserve legal names shared across Android resource types; trim unquoted outer
  whitespace around transparent xliff:g placeholders without changing quoted spaces.

- Report monolingual conversion losses and fresh Android resource-name changes
  before replacing output files.

- Add fresh XLIFF 1.2 output and original-document preservation/editing for
  XLIFF 1.2/2.0/2.1/2.2, including multiple files, nested groups, positional or
  categorical plural groups, segments, inline codes and extension metadata.

- Preserve segmented-source/target ordering, enforce inline codes when filling
  empty targets, update explicit primary language labels on retargeting and
  reject unsupported state changes instead of silently downgrading them.

- Add PO/JSON byte-preserving round trips and scoped gettext edits through polib,
  retaining plural source text, indexed forms, obsolete order and metadata.

- Add atomic TS/PO/JSON conversion and CLI dispatch with explicit field-loss
  acknowledgement, including changed gettext plural rules.

- Require plural form counts to match declared rules before writing new output;
  keep incomplete retained inputs visibly untranslated and source-locale edits
  explicit in the PO header. Preserve interleaved contexts in fresh TS output.

- Preserve original Qt TS documents through versioned canonical JSON and scoped
  translation edits, including positional plurals, length variants and byte nodes.
  Reject unsupported metadata/shape changes before replacing outputs.

- Add attributed catalog compatibility types and keep internal DTD declarations
  during edits; retain exact bytes on unchanged round trips.

- Add ordered provider fallbacks, persistent cooldowns, distinct model assignment
  and reproducible actual-model identities. Migrate existing response caches
  without changing saved votes; preserve pending work when alternatives fail.

- Add optional OpenAI-compatible transport that honors provider retry timing
  without SDK retry waits, plus HTTP failure and cache-resume tests.

- Preserve provider-reported model identities separately from routed labels;
  prevent aliases from supplying duplicate votes and make concurrent callers
  return the same durable fallback selection. Historical reported IDs stay unknown.

- Add strict bounded numbered classification, three-model consensus and useful
  rare-language protection, with durable model-response caching and retry evidence.

- Add atomic classification input/coverage snapshots and documented canonical
  aliases for legacy Serbian Ijekavian and Meitei Mayek locale labels; preserve
  raw locale spellings and source bytes.

- Add per-unit family mappings and duplicate alias provenance; enforce active
  policies consistently after revisions.

- Add schema-v2 origin lineage and transactional migration of snapshot-aware v1
  corpora; reject older schemas with explicit recovery guidance.

- Preserve inline XML through atomic TMX export and reimport, retaining original
  source votes, compact links and decision metadata.

- Verify imported references against original TU content and retain local copies
  of referenced snapshots. Refuse export paths overlapping database files.

- Add streaming TMX/TS inventory with SHA-256 identities, explicit partial counts
  and atomic JSONL manifests.

- Add TMX records preserving language spelling, inline XML and source ordinals.

- Add SQLite candidates and deterministic weighted source-family votes.

- Preserve compressed content-addressed source snapshots so raw provenance
  survives input replacement; retain resumable commits only for valid identities.

- Add original synthetic tests and a runnable source-voting example.

## 2026-10-18: documentation plugins

- Use MaterialX search, inherited metadata and a topic index; keep ordered navigation in awesome-nav.
- The documentation wrapper installs the plugins required by this site.
- Strict documentation build and rendered output checks passed.
