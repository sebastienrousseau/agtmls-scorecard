<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Development Guide

Single entry point for working on `agtmls-scorecard`: toolchain setup, local CI gate
reproduction, repository layout, and lockstep release flow.

## Toolchain

| Tool | Version | Purpose |
| :--- | :--- | :--- |
| Python | 3.10+ | Stdlib-only runtime across Python 3.10 through 3.14 |
| Hatchling | build backend | Packaging defined in `pyproject.toml` |

## Everyday Commands

```console
python3 -m unittest discover -s tests
PYTHONPATH=src python3 -m agtmls_scorecard . --json
```

## Layout

- `src/agtmls_scorecard/`: Rubric checks, result states (`pass`, `fail`, `n/a`, `unverified`), CLI.
- `tests/`: Positive and false-positive guard tests for every check.
- `docs/adr/0001-unverified-is-not-a-pass.md`: Core design invariant.

## Lockstep Release Model

`agtmls-scorecard` releases in lockstep with all eight AgtMLS family repositories on the
`0.0.x` patch line (`v0.0.1` -> `v0.0.999` -> `v0.1.0`). Commits and release
tags are signed with keys in `KEYS.asc`. See
[`agtmls/docs/IMPLEMENTATION-PLAN.md`](https://github.com/sebastienrousseau/agtmls/blob/main/docs/IMPLEMENTATION-PLAN.md)
for the shared family roadmap and audit scorecard.
