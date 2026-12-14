---
this_file: WORK.md
---

# Work log

## Release and backlog check

- PyPI attests that the 1.1.2 wheel and sdist came from `release.yml` in the
  `pypi` environment. The workflow passed actionlint. `publish.sh` passed
  ShellCheck and Bash syntax checks.
- Installed the published translation, sources and review extras on Python
  3.12 with abersetz 1.1.1. The sample produced one memory hit, seven kept
  translations and zero pending units. QA and Qt scan reported zero findings.
  The reviewer served its frontend and eight-unit catalog over HTTP.
- `./test.sh` passed with 2,064 Python, 66 ICU and 14 reviewer tests.
  Pytest reported three warnings. Ruff and the reviewer build passed.
- The latest strict docs build used fly-january 0.2.1 with `chrome: none`
  (`e41a1c4`), checked 107 Markdown files and verified 106 print chapters.

[PLAN.md](PLAN.md) gives the remaining checks. Earlier work logs are in Git.
