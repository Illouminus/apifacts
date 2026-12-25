# GET /api/rest_v1/page/summary/{title} for a page that does not exist returns HTTP 404 with a short application/json body carrying a type field.

**Wikipedia (MediaWiki Action API and Wikimedia REST API) · GET /api/rest_v1/page/summary/{title} · HTTP 404**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-25 · 428 confirmations from 1 vantage

## What to do

1. No client-side fix known (by design).

## Example

What probe [`af:wikipedia:probe:rest-summary-not-found`](../../probes/wikipedia/rest-summary-not-found.yaml) sends (prod) and what it checks in the answer.

```http
GET https://en.wikipedia.org/api/rest_v1/page/summary/Agent_facts_probe_no_such_page
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 404
Content-Type: <matches ^application/json>

{
  "type": "…"
}
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:wikipedia:probe:rest-summary-not-found` (declarative, [source](../../probes/wikipedia/rest-summary-not-found.yaml))

Observations: none from reporters yet.

## Machine access

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://en.wikipedia.org/api/rest_v1/page/summary/{title}"},"error":{"status":404}}'
```

YAML: [facts/wikipedia/rest-summary-not-found-404.yaml](../../facts/wikipedia/rest-summary-not-found-404.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
