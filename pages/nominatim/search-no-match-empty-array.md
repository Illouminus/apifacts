# GET /search?format=json for a query that matches nothing returns HTTP 200 with an empty JSON array \[\], not a 404 or an error object.

**OpenStreetMap Nominatim · GET /search · HTTP 200**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-25 · 427 confirmations from 1 vantage

## What to do

1. No client-side fix known (by design).

## Example

What probe [`af:nominatim:probe:search-no-match`](../../probes/nominatim/search-no-match.yaml) sends (prod) and what it checks in the answer.

```http
GET https://nominatim.openstreetmap.org/search?q=agentfactsnosuchplacexyz&format=json
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 200
Content-Length: 2
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:nominatim:probe:search-no-match` (declarative, [source](../../probes/nominatim/search-no-match.yaml))

Observations: none from reporters yet.

## Machine access

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://nominatim.openstreetmap.org/search"},"error":{"status":200}}'
```

YAML: [facts/nominatim/search-no-match-empty-array.yaml](../../facts/nominatim/search-no-match-empty-array.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
