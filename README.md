<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

<p align="center">
  <img src="https://cloudcdn.pro/agtmls/v1/logos/agtmls.svg" alt="AgtMLS logo" width="128" />
</p>

<h1 align="center">agtmls-scorecard</h1>

<p align="center">
  Score a repository against the AgtMLS rubric and report how much of the rubric could actually be evaluated.
</p>

<p align="center">
  <a href="https://github.com/sebastienrousseau/agtmls-scorecard/actions"><img src="https://img.shields.io/github/actions/workflow/status/sebastienrousseau/agtmls-scorecard/ci.yml?style=for-the-badge&logo=github" alt="Build" height="28" /></a>
  <a href="https://pypi.org/project/agtmls-scorecard/"><img src="https://img.shields.io/pypi/v/agtmls-scorecard.svg?style=for-the-badge&color=fc8d62&logo=python" alt="PyPI" height="28" /></a>
  <a href="https://sebastienrousseau.com/agtmls/"><img src="https://img.shields.io/badge/docs-reference-blue.svg?style=for-the-badge&labelColor=555555&logo=markdown" alt="Docs" height="28" /></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/sebastienrousseau/agtmls-scorecard"><img src="https://img.shields.io/ossf-scorecard/github.com/sebastienrousseau/agtmls-scorecard?style=for-the-badge&label=OpenSSF%20Scorecard&logo=openssf" alt="OpenSSF Scorecard" height="28" /></a>
  <a href="LICENSE-APACHE"><img src="https://img.shields.io/badge/license-Apache--2.0%20OR%20MIT-blue.svg?style=for-the-badge" alt="License: Apache-2.0 OR MIT" height="28" /></a>
  <a href="docs/POLICIES.md"><img src="https://img.shields.io/badge/python-3.10%2B-93450a.svg?style=for-the-badge&logo=python" alt="Python 3.10+" height="28" /></a>
</p>

<p align="center">
  <img src="https://cloudcdn.pro/agtmls/v1/images/ecosystem-architecture-v1.svg" alt="AgtMLS Eight-Repository Lockstep Ecosystem Architecture" width="100%" />
</p>

---

## Contents

**Getting started**

- [Install](#install): `pipx install agtmls-scorecard` or `uvx agtmls-scorecard`
- [Requirements](#requirements): toolchain floor, platforms
- [Quick Start](#quick-start): score a repository with both `--fail-under` and `--min-coverage`

**The agtmls-scorecard ecosystem**

- [The agtmls-scorecard ecosystem](#the-agtmls-scorecard-ecosystem): all eight lockstep AgtMLS repositories

**Library reference**

- [Capabilities at a glance](#capabilities-at-a-glance): the current surface by theme
- [Ecosystem comparison](#ecosystem-comparison): short matrix; full table at [`docs/COMPARISON.md`](docs/COMPARISON.md)
- [Benchmarks](#benchmarks): performance budgets and measurement policy
- [Features](#features): core design, contracts and guarantees
- [Configuration](#configuration): options, inputs and environment variables
- [Examples](#examples): runnable examples and fixtures

**Operational**

- [When not to use agtmls-scorecard](#when-not-to-use-agtmls-scorecard): explicit boundaries and non-goals
- [Development](#development): local commands, tests and CI gates
- [Security](#security): vulnerability reporting, boundaries and supply-chain controls
- [Documentation](#documentation): reference docs and shared implementation plan
- [Stability guarantees](#stability-guarantees): SemVer axis, output stability and toolchain floor
- [License](#license)

---

## Install

### As a CLI tool

```bash
pipx install agtmls-scorecard==0.0.37
# or one-shot:
uvx agtmls-scorecard==0.0.37 .
```

The package brings a manual page: `share/man/man1/agtmls-scorecard.1` in the
environment. With that environment active, `man agtmls-scorecard` finds it.

---

## Requirements

- **Python 3.10+** (zero runtime dependencies, standard library only).

---

## Quick Start

```bash
agtmls-scorecard .
agtmls-scorecard ../other-repo --json
agtmls-scorecard . --fail-under 8 --min-coverage 0.4
```

Use `--fail-under` **with** `--min-coverage`: a 10/10 at 40% coverage is a true
statement about 40% of the rubric and says nothing about the rest.

---

## The agtmls-scorecard ecosystem

`agtmls-scorecard` automates the quality rubric published in `agtmls/docs/SCORECARD.md` across the eight-repository family.

| Component | Purpose | Use case |
| :--- | :--- | :--- |
| [`agtmls`](https://github.com/sebastienrousseau/agtmls) | The registry, CLI and reference implementation (Python) | Install, verify and audit skills |
| [`agtmls-spec`](https://github.com/sebastienrousseau/agtmls-spec) | Normative documents, rules as data, schemas, conformance corpus | Implement a conforming tool |
| [`agtmls-core`](https://github.com/sebastienrousseau/agtmls-core) | Rust engine: digest, rules, analyzers, lockfile | Embed verification in a Rust tool |
| [`agtmls-wasm`](https://github.com/sebastienrousseau/agtmls-wasm) | `@sebastienrousseau/agtmls-wasm`, the engine compiled to WebAssembly | Run the analyzer in Node or a browser |
| [`agtmls-action`](https://github.com/sebastienrousseau/agtmls-action) | GitHub Action emitting SARIF to code scanning | Audit skills in pull requests |
| [`agtmls-mcp`](https://github.com/sebastienrousseau/agtmls-mcp) | Model Context Protocol server over stdio | Give an agent registry tools and resources |
| [`agtmls-lsp`](https://github.com/sebastienrousseau/agtmls-lsp) | Language server: diagnostics, frontmatter completion, code actions | Author skills in an editor |
| [`agtmls-scorecard`](https://github.com/sebastienrousseau/agtmls-scorecard) | Automated rubric scorer against `agtmls/docs/SCORECARD.md` | Gate repository quality in CI |

---

## Capabilities at a glance

| Area | Capability | Status |
| :--- | :--- | :--- |
| Dual reporting | Prints both **score** and **coverage** on every run | Shipped |
| Four strict states | `pass`, `fail`, `n/a` (reason required), `unverified` (counts against coverage) | Shipped |
| CI gating | `--fail-under` combined with `--min-coverage` plus `--json` output | Shipped |
| Zero dependencies | Pure Python stdlib (`dependencies = []`) | Shipped |

---

## Ecosystem comparison

`agtmls-scorecard` refuses to hide unevaluated criteria behind a high score: every `unverified` item counts against coverage and requires an explicit reason.

| State | Score | Coverage | Meaning |
| :--- | :---: | :---: | :--- |
| `pass` | Yes | Yes | Checked, and it holds |
| `fail` | Yes | Yes | Checked, and it does not |
| `n/a` | Excluded | Excluded | Genuinely inapplicable (reason required) |
| `unverified` | Excluded | Counts against | Cannot be decided automatically (reason required) |

See [`docs/COMPARISON.md`](docs/COMPARISON.md) for the complete family matrix.

---

## Benchmarks

Offline static inspection completes in under 100 ms per repository using Python stdlib only.

---

## Features

### Unverified is not a pass

Constructing a `Result` with state `n/a` or `unverified` without an explicit
reason raises immediately (see [ADR 0001](docs/adr/0001-unverified-is-not-a-pass.md)).
Every new check ships with both a violation test and a false-positive guard.

---

## Configuration

| Flag | Effect |
| :--- | :--- |
| `--json` | Emit machine-readable JSON scorecard report |
| `--fail-under <score>` | Exit non-zero if computed score falls below threshold |
| `--min-coverage <ratio>` | Exit non-zero if rubric coverage falls below ratio (`0.0` to `1.0`) |

---

## Examples

- `agtmls-scorecard . --fail-under 8 --min-coverage 0.4`
- [`tests/`](tests/): 52 unit tests pinning both detections and false-positive guards.

---

## When not to use agtmls-scorecard

- **Running builds or test suites.** `agtmls-scorecard` reads committed evidence and CI artifacts rather than executing builds.
- **Replacing human review.** Subjective criteria remain explicitly `unverified`.

---

## Development

```bash
python3 -m unittest discover -s tests
PYTHONPATH=src python3 -m agtmls_scorecard .
```

---

## Security

Zero runtime dependencies, read-only local filesystem inspection, OIDC Trusted Publishing to PyPI with Sigstore build attestations, and `harden-runner` `egress-policy: block` in CI.

Report vulnerabilities according to [`SECURITY.md`](SECURITY.md).

---

## Documentation

| Document | Purpose |
| :--- | :--- |
| [`docs/adr/0001-unverified-is-not-a-pass.md`](docs/adr/0001-unverified-is-not-a-pass.md) | Why `unverified` counts against coverage |
| [`tests/`](tests/) | Unit test suite |
| [`DEVELOPMENT.md`](DEVELOPMENT.md) | Toolchain setup and local CI reproduction |
| [`docs/POLICIES.md`](docs/POLICIES.md) | Toolchain floor, dependency and support policies |
| [`docs/COMPARISON.md`](docs/COMPARISON.md) | Ecosystem comparison context |
| [`AGENTS.md`](AGENTS.md) | Invariants for AI-assisted contributors |
| [`SECURITY.md`](SECURITY.md) | Private disclosure policy and trust boundaries |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Pull request and commit signing guidelines |
| [`CHANGELOG.md`](CHANGELOG.md) | Per-release history |
| [`agtmls/docs/IMPLEMENTATION-PLAN.md`](https://github.com/sebastienrousseau/agtmls/blob/main/docs/IMPLEMENTATION-PLAN.md) | Shared family roadmap and scored audit |

---

## Stability guarantees

- **SemVer axis:** strict `0.0.x` patch line in lockstep across all eight family repos.
- **Toolchain floor:** Python 3.10+ until upstream EOL.

---

## License

Dual-licensed under the **Apache License, Version 2.0** and the **MIT License**,
at your option:

- [Apache License, Version 2.0](LICENSE-APACHE)
- [MIT License](LICENSE-MIT)

<p align="right"><a href="#contents">Back to Top</a></p>
