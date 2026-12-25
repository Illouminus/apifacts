# GET /w/api.php with a maxlag parameter the replicas exceed returns HTTP 200, not 503: the error is in the JSON body (error.code maxlag) and the MediaWiki-API-Error header, with Retry-After: 5 and X-Database-Lag headers.

**Wikipedia (MediaWiki Action API and Wikimedia REST API) · GET /w/api.php · HTTP 200 `maxlag`**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-25 · 220 confirmations from 1 vantage

## What to do

1. Wait the number of seconds in Retry-After, then retry (≤ 3 attempts).

## Example

What probe [`af:wikipedia:probe:action-maxlag`](../../probes/wikipedia/action-maxlag.yaml) sends (prod) and what it checks in the answer.

```http
GET https://en.wikipedia.org/w/api.php?action=query&meta=siteinfo&format=json&maxlag=-1
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 200
MediaWiki-API-Error: maxlag
Retry-After: 5
X-Database-Lag: …

{
  "error": {
    "code": "maxlag"
  }
}
```

## In your code

Fix 1:

```python
import time

for attempt in range(3):
    response = client.send(request)
    if "Retry-After" not in response.headers:
        break
    time.sleep(float(response.headers["Retry-After"]))
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:wikipedia:probe:action-maxlag` (declarative, [source](../../probes/wikipedia/action-maxlag.yaml))

Observations: none from reporters yet.

## Machine access

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://en.wikipedia.org/w/api.php"},"error":{"status":200}}'
```

YAML: [facts/wikipedia/action-api-maxlag-http-200.yaml](../../facts/wikipedia/action-api-maxlag-http-200.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
