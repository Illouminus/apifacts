# `This rubygem could not be found.`

**RubyGems.org · GET /api/v1/versions/{gem} · HTTP 404**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-15 · 480 confirmations from 1 vantage

> GET /api/v1/versions/{gem}.json for a gem that does not exist returns HTTP 404 with the text/plain body "This rubygem could not be found.", not JSON.

## What to do

1. No client-side fix known (by design).

## Example

What probe [`af:rubygems:probe:versions-not-found`](../../probes/rubygems/versions-not-found.yaml) sends (prod) and what it checks in the answer.

```http
GET https://rubygems.org/api/v1/versions/agent-facts-probe-no-such-gem.json
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 404
Content-Type: <matches ^text/plain>

body contains "This rubygem could not be found."
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:rubygems:probe:versions-not-found` (declarative, [source](../../probes/rubygems/versions-not-found.yaml))

Observations: none from reporters yet.

## Related errors

- [`This rubygem could not be found.`](gem-not-found-404-plain-text.md) · GET /api/v1/gems/{gem} · HTTP 404

## Machine access

Match signature (what `check()` matches): `this rubygem could not be found.`

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://rubygems.org/api/v1/versions/{gem}"},"error":{"status":404,"body_excerpt":"this rubygem could not be found."}}'
```

YAML: [facts/rubygems/versions-not-found-404-plain-text.yaml](../../facts/rubygems/versions-not-found-404-plain-text.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
