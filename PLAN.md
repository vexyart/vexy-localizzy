---
this_file: PLAN.md
---

# Plan

## Release dependency

- Switch the abersetz development dependency to PyPI. Remove the editable source, refresh the root lock and sync the translation extra without a sibling checkout.

## Catalog upgrades and translation

- Preserve provenance and disambiguate relocated and loose matches. Drop stale `extra-localizzy-key` on relocated and fuzzy ports. Index id-bearing APPROVED rows by context, source and comment too. Check changed IDs and equal sources with different comments.
- Revive returning vanished messages as unfinished. Upgrade a FRESH message whose only APPROVED match is vanished and check its text and state.
- Keep empty-source FRESH messages from consuming APPROVED rows. Check that every APPROVED ordinal is actually ported or retired, including a candidate encountered first by an empty row.
- Assign competing fuzzy matches by descending score. Reverse the FRESH rows and check that the best pair still wins.
- Write NEW, RETIRED and the upgrade report as one transaction. Inject a failure during the second and third writes and compare all three outputs with their previous bytes.
- Share the translate and upgrade cache validation identity. Check reuse across compatible commands and invalidation when the installed abersetz version changes.
- Splice only the translation subtree of an edited TS message. Change a translation and compare FRESH-owned markup and numeric character references byte for byte.
- Restore the earlier RETIRED file when project upgrade fails. Force a failure after RETIRED is written, including an error other than pending messages, and check the original bytes.
- Write replacement shards before removing old shards. Fail the second write during `shard split --force` and check the prior set survives.
- Give provider and engine outages a distinct CLI exit code. Compare a simulated outage with invalid input, which exits 2.
- Preserve keyboard shortcuts in pseudo-localization. Check `Ctrl+S` alone and inside a label.
- Preserve package re-exports when rerunning the module mover. Run the rewriter twice on imports of `TextPolicy` from `qa` and `Corpus` from `corpus`.

## Qt tools

- Resolve relative compilation directories against the database directory. Run from another working directory and check the source path and clang working directory.
- Verify the clang scanner on a real compilation database and move the two scope rules to the AST. Compare diagnostics on a real project, then check `QT-NS-004` and `QT-STATIC-005` against namespace and static-scope examples.
- Evaluate the two proposed Qt scanner rules. Try `QCoreApplication::translate` with an undeclared context and a lambda calling `tr()` before translator installation.
- Prototype assisted Qt instrumentation as a dry-run diff. Check proposed `tr()` wrappers and `Q_OBJECT` insertions against scanner findings.

## Quality and integrations

- Calibrate judge scores against human review. Measure agreement on review ledgers before using scores as a gate.
- Decide how to offer COMET quality estimation. Exercise a real model before choosing a package extra or keeping the documented manual install.
- Keep a nightly vocabulary benchmark series. Run export, translate and compare on a schedule and retain successive results.
- Re-benchmark translation models quarterly. Compare model results on the vocabulary corpus and a held-out reviewed catalog.
- Define catalog ownership for Crowdin or Weblate synchronization. Round-trip a catalog and verify that reviewed targets survive.
- Define the application format policy for ICU translation. Exercise a plural message with an explicit policy before enabling catalog translation.
