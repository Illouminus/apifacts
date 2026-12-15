# GET /works with rows above 1000 returns HTTP 400 with {"status": "failed", "message": \[{"type": ...}\]}: message is an array of validation errors, not a string.

**Crossref REST API · GET /works · HTTP 400**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-15 · 254 confirmations from 1 vantage

## What to do

1. Set query parameter rows to 1000.

## Example

What probe [`af:crossref:probe:rows-over-limit`](../../probes/crossref/rows-over-limit.yaml) sends (prod) and what it checks in the answer.

```http
GET https://api.crossref.org/works?rows=1001
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 400

{
  "status": "failed",
  "message": [
    {
      "type": "…"
    }
  ]
}
```

## In your code

Fix 1:

```python
params["rows"] = "1000"
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:crossref:probe:rows-over-limit` (declarative, [source](../../probes/crossref/rows-over-limit.yaml))

Observations: none from reporters yet.

## Related errors

- [GET /works with offset above 10000 returns HTTP 400: deep paging needs the cursor parameter (cursor=\* then next-cursor) instead of offset.](works-deep-offset-400.md) · GET /works · HTTP 400

## Machine access

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://api.crossref.org/works"},"error":{"status":400}}'
```

YAML: [facts/crossref/works-rows-over-1000-400.yaml](../../facts/crossref/works-rows-over-1000-400.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
