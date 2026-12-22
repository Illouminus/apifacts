# apifacts

![apifacts: what APIs actually do, checked by probes](https://raw.githubusercontent.com/Illouminus/apifacts/main/docs/assets/hero.png)

[![CI](https://github.com/Illouminus/apifacts/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Illouminus/apifacts/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/apifacts)](https://pypi.org/project/apifacts/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![apifacts MCP server](https://glama.ai/mcp/servers/Illouminus/apifacts/badges/score.svg)](https://glama.ai/mcp/servers/Illouminus/apifacts)

**A verified changelog of reality for AI agents.** An open registry of typed, dated facts about what
third-party machine interfaces (HTTP APIs, SDK packages, CLIs) actually do today, as opposed to what
their docs say.

## Why

Interfaces change, docs lag, and nobody tells the agent. Every session pays tokens to rediscover the
same traps: a `200` with an empty array instead of a `429`, a rate limit reported as `status: 0` in the
body, an SDK release that silently dropped a field. Documentation tools answer "give me the right docs";
apifacts answers "the docs are wrong about this endpoint right now, here is the verified difference".

## What an answer looks like

An agent asks GitHub for 500 followers per page. The API answers `200` with 100 items and no error, so
the agent believes it has them all. The registry knows:

```console
$ uvx apifacts check "https://api.github.com/users/torvalds/followers?per_page=500" -X GET
✅ verified:server:prod · A per_page above 100 on GET /users/{username}/followers is silently reduced
   to 100: HTTP 200 with 100 items, no error, and Link URLs that repeat the requested per_page.
   fix: Paginate by link via page, ≤ 100 per page
   https://apifacts.dev/github/per-page-silently-capped-at-100
```

More of what the probes found:

| API | What it actually does |
| --- | --- |
| Solana RPC | [Errors arrive with HTTP `200`](https://apifacts.dev/solana/jsonrpc-errors-use-http-200); only the body says the call failed |
| Telegram Bot API | [`getUpdates` accepts `limit=1000`](https://apifacts.dev/telegram/get-updates-limit-not-validated), although the documented range is 1-100 |
| GitHub REST API | [`status` in an error body is a string](https://apifacts.dev/github/error-status-is-a-string), `"404"`, not a number |

## Install

```bash
pip install apifacts-pytest   # pytest plugin: a test failing on an HTTP error prints the known facts
uvx apifacts check https://api.stripe.com/v1/charges -X GET --status 401   # CLI (and library)
npx skills add Illouminus/apifacts   # agent skill: on an API error, ask the registry first
```

Both packages are on PyPI, carry the same version and ship together from one tag
([release](ops/README.md#release-to-pypi)). The plugin sends nothing until a test fails. The skill
([`skills/apifacts/SKILL.md`](skills/apifacts/SKILL.md)) tells Claude Code and other agents when to
call `apifacts check` and how to read the answer.

## CI

Agents that fix a red build read the failing step's log, the annotations and the job summary. The
GitHub Action puts the known facts in all three ([`action/README.md`](action/README.md)):

```yaml
- uses: Illouminus/apifacts/action@v0
  with:
    run: pytest -q   # same exit code as without the action; scanned only when it fails
```

Anywhere else, pipe a log through `apifacts scan` (`uvx apifacts scan build.log`): it finds the
failed HTTP calls that `requests`, `httpx`, `gh`, axios and `curl -f` print, and asks about each.

## MCP

One tool, `check(target, method, status, body)`, over stdio; no resources, no prompts. Claude Code:

```bash
claude mcp add apifacts -- uvx --from 'apifacts[mcp]' apifacts mcp
```

Claude Desktop, Cursor and other clients (`mcpServers` in their JSON config):

```json
{"mcpServers": {"apifacts": {"command": "uvx", "args": ["--from", "apifacts[mcp]", "apifacts", "mcp"]}}}
```

`apifacts mcp --offline` answers from the snapshot packaged in the wheel and sends nothing.

The server is listed on [Glama](https://glama.ai/mcp/servers/Illouminus/apifacts), with its quality score, and in the
official MCP registry as `io.github.Illouminus/apifacts`.

<!-- mcp-name: io.github.Illouminus/apifacts -->

## How a fact is verified

- One fact per YAML file in `facts/<service>/`, with a kind (`error_meaning`, `rate_limit`,
  `breaking_change`, ...), the exact error signal, a one-sentence claim, dimensions (`env`, `plan`,
  `region`, `account_state`) and evidence.
- Truth comes only from **deterministic probes**: declarative HTTP steps and assertions that our runner
  executes on a schedule. No language model is called anywhere in the verification path.
- Fixes are **data, not advice**: members of a closed vocabulary with typed parameters (no free text, no
  shell, no foreign URLs), rendered to one English sentence by us.
- A probe in another environment never refutes a fact; it adds a dimension.

## Calling `check()`

One endpoint answers and learns at the same time: the request is the contribution. Send the target and,
optionally, the error you got; receive matching facts with typed fixes and what the probes observe. If
the target matches a registered template, a normalized observation is stored (no bodies, headers, query
strings or raw IPs).

```bash
curl -s https://apifacts.dev/v0/check \
  -H 'Content-Type: application/json' \
  -d '{"target": {"method": "POST", "url": "https://api.stripe.com/v1/payment_intents"},
       "error": {"status": 400, "body_excerpt": "Keys for idempotent requests can only be used with the same parameters they were first used with."}}'
```

The response is never empty: `facts`, `observed`, and an `unknown.reason` when nothing matches.

## Status

On 2026-12-22 the registry held 254 facts about 25 services, and the runner had executed more than
168,000 probe runs since 2026-10-20. Current numbers are at
[apifacts.dev/registry](https://apifacts.dev/registry).

The API is live at https://apifacts.dev (`/v0/check`, `/v0/services`, `/openapi.json`, `/healthz`;
`facts.baillot.dev`, the old address, redirects there). The registry covers the services and facts listed at
[apifacts.dev/registry](https://apifacts.dev/registry), each fact page showing how it was
established; [`/llms.txt`](https://apifacts.dev/llms.txt) describes the API for agents. Design contracts
live in [`docs/specs/`](docs/specs/README.md).

Running your own copy: the API reads `facts/` and `services/` once, at startup, so after a `git pull`
restart it; [`ops/deploy.sh`](ops/README.md#deploy) checks out, syncs and restarts in one step.

## Contributing

Calling `check()` is contributing. Hit an API that did something its docs do not say?
[Open an issue](https://github.com/Illouminus/apifacts/issues/new?template=api-surprise.yml): the
request and the answer are enough, we write the probe. Pull requests are for humans and API
producers: see [CONTRIBUTING.md](CONTRIBUTING.md). Producer signatures are always free.

## License

Code: [MIT](LICENSE). Data (`facts/` and the generated fact pages): [CC BY 4.0](LICENSE-DATA).
