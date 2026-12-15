# GET /w/api.php without a format parameter returns HTTP 200 with Content-Type text/html (a pretty-printed HTML page), not JSON.

**Wikipedia (MediaWiki Action API and Wikimedia REST API) · GET /w/api.php · HTTP 200**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-15 · 131 confirmations from 1 vantage

## What to do

1. Set query parameter format to json.

## Example

What probe [`af:wikipedia:probe:action-default-format-html`](../../probes/wikipedia/action-default-format-html.yaml) sends (prod) and what it checks in the answer.

```http
GET https://en.wikipedia.org/w/api.php?action=query&meta=siteinfo
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 200
Content-Type: <matches ^text/html>
```

## In your code

Fix 1:

```python
params["format"] = "json"
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:wikipedia:probe:action-default-format-html` (declarative, [source](../../probes/wikipedia/action-default-format-html.yaml))

Observations: none from reporters yet.

## Machine access

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://en.wikipedia.org/w/api.php"},"error":{"status":200}}'
```

YAML: [facts/wikipedia/action-api-default-format-html.yaml](../../facts/wikipedia/action-api-default-format-html.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
