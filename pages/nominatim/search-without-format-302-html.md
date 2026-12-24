# GET /search without a format parameter returns HTTP 302 to the HTML search page (ui/search.html), not JSON results.

**OpenStreetMap Nominatim · GET /search · HTTP 302**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-24 · 409 confirmations from 1 vantage

## What to do

1. Set query parameter format to jsonv2.

## Example

What probe [`af:nominatim:probe:search-default-format`](../../probes/nominatim/search-default-format.yaml) sends (prod) and what it checks in the answer.

```http
GET https://nominatim.openstreetmap.org/search?q=Paris
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 302
Location: <matches ui/search\.html>
```

## In your code

Fix 1:

```python
params["format"] = "jsonv2"
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:nominatim:probe:search-default-format` (declarative, [source](../../probes/nominatim/search-default-format.yaml))

Observations: none from reporters yet.

## Machine access

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://nominatim.openstreetmap.org/search"},"error":{"status":302}}'
```

YAML: [facts/nominatim/search-without-format-302-html.yaml](../../facts/nominatim/search-without-format-302-html.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
