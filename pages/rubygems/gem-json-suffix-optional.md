# GET /api/v1/gems/{gem} without the documented .json suffix also returns HTTP 200 with application/json, the same document as /api/v1/gems/{gem}.json.

**RubyGems.org · GET /api/v1/gems/{gem} · HTTP 200**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-11-30 · 1 confirmation from 1 vantage

## What to do

1. No client-side fix known (by design).

## Example

What probe [`af:rubygems:probe:gem-without-json-suffix`](../../probes/rubygems/gem-without-json-suffix.yaml) sends (prod) and what it checks in the answer.

```http
GET https://rubygems.org/api/v1/gems/rake
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 200
Content-Type: <matches ^application/json>
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:rubygems:probe:gem-without-json-suffix` (declarative, [source](../../probes/rubygems/gem-without-json-suffix.yaml))

Observations: none from reporters yet.

## Related errors

- [`This rubygem could not be found.`](gem-not-found-404-plain-text.md) · GET /api/v1/gems/{gem} · HTTP 404

## Machine access

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://rubygems.org/api/v1/gems/{gem}"},"error":{"status":200}}'
```

YAML: [facts/rubygems/gem-json-suffix-optional.yaml](../../facts/rubygems/gem-json-suffix-optional.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
