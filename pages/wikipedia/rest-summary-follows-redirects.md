# GET /api/rest_v1/page/summary/{title} for a redirect title (UK) returns HTTP 200 with the summary of the target page (titles.canonical United_Kingdom), not a 3xx: compare titles.canonical with the requested title to detect it.

**Wikipedia (MediaWiki Action API and Wikimedia REST API) · GET /api/rest_v1/page/summary/{title} · HTTP 200**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-24 · 409 confirmations from 1 vantage

## What to do

1. No client-side fix known (by design).

## Example

What probe [`af:wikipedia:probe:rest-summary-redirect`](../../probes/wikipedia/rest-summary-redirect.yaml) sends (prod) and what it checks in the answer.

```http
GET https://en.wikipedia.org/api/rest_v1/page/summary/UK
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 200

{
  "titles": {
    "canonical": "United_Kingdom"
  }
}
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:wikipedia:probe:rest-summary-redirect` (declarative, [source](../../probes/wikipedia/rest-summary-redirect.yaml))

Observations: none from reporters yet.

## Related errors

- [GET /api/rest_v1/page/summary/{title} for a page that does not exist returns HTTP 404 with a short application/json body carrying a type field.](rest-summary-not-found-404.md) · GET /api/rest_v1/page/summary/{title} · HTTP 404

## Machine access

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://en.wikipedia.org/api/rest_v1/page/summary/{title}"},"error":{"status":200}}'
```

YAML: [facts/wikipedia/rest-summary-follows-redirects.yaml](../../facts/wikipedia/rest-summary-follows-redirects.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
