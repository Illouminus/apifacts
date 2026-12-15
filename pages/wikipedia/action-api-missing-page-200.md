# GET /w/api.php?action=query&titles=... for a page that does not exist returns HTTP 200, not 404: the page is listed with a missing flag (with formatversion=2, "missing": true in the pages array; by default an object keyed "-1" with "missing": "").

**Wikipedia (MediaWiki Action API and Wikimedia REST API) · GET /w/api.php · HTTP 200**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-15 · 131 confirmations from 1 vantage

## What to do

1. Set query parameter formatversion to 2.

## Example

What probe [`af:wikipedia:probe:action-missing-page`](../../probes/wikipedia/action-missing-page.yaml) sends (prod) and what it checks in the answer.

Step 1 → HTTP 200:

```http
GET https://en.wikipedia.org/w/api.php?action=query&titles=Agent+facts+probe+no+such+page&format=json&formatversion=2
```

Step 2 → HTTP 200:

```http
GET https://en.wikipedia.org/w/api.php?action=query&titles=Agent+facts+probe+no+such+page&format=json
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 200

body contains "\"-1\":{\"ns\":0"
body contains "\"missing\":\"\""
```

## In your code

Fix 1:

```python
params["formatversion"] = "2"
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:wikipedia:probe:action-missing-page` (declarative, [source](../../probes/wikipedia/action-missing-page.yaml))

Observations: none from reporters yet.

## Machine access

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://en.wikipedia.org/w/api.php"},"error":{"status":200}}'
```

YAML: [facts/wikipedia/action-api-missing-page-200.yaml](../../facts/wikipedia/action-api-missing-page-200.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
