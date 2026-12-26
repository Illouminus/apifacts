# GET /w/api.php with an invalid parameter value (here an unknown action) returns HTTP 200, not 4xx: the failure is only in the MediaWiki-API-Error response header (badvalue) and in the JSON body {"error": {"code": "badvalue", ...}}.

**Wikipedia (MediaWiki Action API and Wikimedia REST API) · GET /w/api.php · HTTP 200 `badvalue`**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-26 · 228 confirmations from 1 vantage

## What to do

1. No client-side fix known (by design).

## Example

What probe [`af:wikipedia:probe:action-unknown-action`](../../probes/wikipedia/action-unknown-action.yaml) sends (prod) and what it checks in the answer.

```http
GET https://en.wikipedia.org/w/api.php?action=agentfactsnosuchaction&format=json
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 200
MediaWiki-API-Error: badvalue

{
  "error": {
    "code": "badvalue"
  }
}
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:wikipedia:probe:action-unknown-action` (declarative, [source](../../probes/wikipedia/action-unknown-action.yaml))

Observations: none from reporters yet.

## Machine access

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://en.wikipedia.org/w/api.php"},"error":{"status":200}}'
```

YAML: [facts/wikipedia/action-api-errors-are-http-200.yaml](../../facts/wikipedia/action-api-errors-are-http-200.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
