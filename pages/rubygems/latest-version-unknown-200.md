# GET /api/v1/versions/{gem}/latest.json for a gem that does not exist returns HTTP 200 with {"version": "unknown"}, not a 404: check the version value.

**RubyGems.org · GET /api/v1/versions/{gem}/latest.json · HTTP 200**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-15 · 481 confirmations from 1 vantage

## What to do

1. Call GET /api/v1/gems/{gem} instead.

## Example

What probe [`af:rubygems:probe:latest-not-found`](../../probes/rubygems/latest-not-found.yaml) sends (prod) and what it checks in the answer.

```http
GET https://rubygems.org/api/v1/versions/agent-facts-probe-no-such-gem/latest.json
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 200

{
  "version": "unknown"
}
```

## In your code

Fix 1:

```python
response = client.request("GET", f"/api/v1/gems/{gem}")
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:rubygems:probe:latest-not-found` (declarative, [source](../../probes/rubygems/latest-not-found.yaml))

Observations: none from reporters yet.

## Machine access

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://rubygems.org/api/v1/versions/{gem}/latest.json"},"error":{"status":200}}'
```

YAML: [facts/rubygems/latest-version-unknown-200.yaml](../../facts/rubygems/latest-version-unknown-200.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
