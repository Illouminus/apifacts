# GET /api/v1/search.json returns at most 30 gems per page and ignores per_page (per_page=100 still gives 30); page through with the page parameter.

**RubyGems.org · GET /api/v1/search.json · HTTP 200**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-25 · 814 confirmations from 1 vantage

## What to do

1. Omit query parameter per_page.

## Example

What probe [`af:rubygems:probe:search-page-size`](../../probes/rubygems/search-page-size.yaml) sends (prod) and what it checks in the answer.

```http
GET https://rubygems.org/api/v1/search.json?query=rails&per_page=100
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 200
```

## In your code

Fix 1:

```python
params.pop("per_page", None)
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:rubygems:probe:search-page-size` (declarative, [source](../../probes/rubygems/search-page-size.yaml))

Observations: none from reporters yet.

## Machine access

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://rubygems.org/api/v1/search.json"},"error":{"status":200}}'
```

YAML: [facts/rubygems/search-ignores-per-page.yaml](../../facts/rubygems/search-ignores-per-page.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
