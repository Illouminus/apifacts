# apifacts — what is true now

The one status document of this repository. Every number carries the date it was measured and its
source. Changing what ships, how it runs or a measured number: update this file in the same PR.

## What it is, for whom

An open registry of typed, dated facts about what third-party HTTP APIs, SDKs and CLIs actually do,
verified by deterministic probes. For AI coding agents (and their humans) that hit an API error and
need the verified difference between the docs and reality. Code MIT, data CC BY 4.0.

## What ships

Measured 2026-11-21 on `main` at `34101bd` (source: the repository tree).

| Surface | Where | Version |
|---------|-------|---------|
| `apifacts` library + CLI (`check`, `scan`, `validate`, `pages`, `probe`, `quorum`, `bot`, `stats`, `mcp`) | repository root, PyPI | 0.3.0 (`apifacts/__init__.py`) |
| pytest plugin `apifacts-pytest` | `plugins/pytest/`, PyPI | 0.3.0 |
| MCP server (one tool, `check`, stdio) | `apifacts/mcp_server.py`, `server.json` (`io.github.Illouminus/apifacts`) | 0.3.0 |
| GitHub Action (`apifacts scan` on a failing step) | `action/`, used as `Illouminus/apifacts/action@v0` | tag `v0` |
| Agent skill | `skills/apifacts/SKILL.md` | — |
| HTTP API and fact pages | `https://apifacts.dev` | — |

Release tags in the repository (2026-11-21): `v0.1.0`, `v0.2.0`, `v0.2.1`, `v0.3.0`, `v0`.
Not built: the jest plugin and a client sandbox for `verified:client` facts (spec 07, spec 09 W9).

## How it runs

- Stack: Python 3.12, uv, FastAPI, typer, pydantic v2, httpx, sqlite (`pyproject.toml`).
- Production: a git checkout on one host, systemd user units in `ops/systemd/`: `agentfacts-api`
  (service) and the timers `probe`, `quorum`, `refresh`, `digest`, `indexnow`. No Docker.
  Details: `ops/README.md`.
- Deploy: merge to `main` → CI green → `.github/workflows/deploy.yml` → `ops/deploy.sh`.
- Release: tag `vX.Y.Z` on `main` → `.github/workflows/release.yml` → PyPI (trusted publishing).
- Workflows (2026-11-21): `ci.yml`, `deploy.yml`, `release.yml`.

## Measured

| What | Value | Date | Source |
|------|-------|------|--------|
| Services registered | 25 | 2026-11-30 | `services/*.yaml` |
| Facts | 255 | 2026-12-24 | `facts/**/*.yaml` |
| Facts by status | verified:server:prod 170 · verified:server:sandbox 38 · official 37 · stale 10 · reported 0 | 2026-12-24 | `status:` in `facts/` |
| Facts by kind | error_meaning 88 · silent_behavior 69 · auth_quirk 37 · rate_limit 21 · pagination 16 · deprecation 12 · schema_drift 4 · availability 3 · breaking_change 3 · latency_profile 1 · sandbox_divergence 1 | 2026-12-24 | `kind:` in `facts/` |
| Probe files | 183 in 25 services | 2026-12-24 | `probes/**/*.yaml` |
| Probe runs since 2026-10-20 | 168,888 executed (165,341 pass · 2,958 fail · 589 error); 4,539 more skipped as vantage_blocked | 2026-12-22 | `var/results.jsonl` on the host |
| Generated pages | 369 Markdown files | 2026-12-24 | `pages/` |
| Test files | 82 | 2026-11-21 | `tests/`, `plugins/pytest/tests/` |
| Live API | `/healthz` ok, `registry_version` 2026-11-15; `/v0/services` 15 services, 211 facts | 2026-11-21 | `https://apifacts.dev` |

Facts per service (2026-12-24, `facts/<service>/`): github 29 · stripe 26 · google-sheets 20 ·
google-firestore 19 · salesforce 18 · google-gemini 17 · pypi 16 · telegram 16 · google-calendar 14 ·
solana 14 · crates-io 6 · wikipedia 6 · anthropic 5 · npm-registry 5 · openai 5 · rubygems 5 ·
crossref 4 · docker-hub 4 · hacker-news 4 · linear 4 · nominatim 4 · open-meteo 4 · resend 4 ·
arxiv 3 · wikidata 3.

Usage (external `check()` callers, downloads, readers): not measured in this repository; the
weekly digest computes it on the host (`ops/README.md`, "Adoption", "Readers").

