# GET /works with offset above 10000 returns HTTP 400: deep paging needs the cursor parameter (cursor=\* then next-cursor) instead of offset.

**Crossref REST API · GET /works · HTTP 400**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-24 · 409 confirmations from 1 vantage

## What to do

1. Paginate by next-cursor via cursor, ≤ 1000 per page.

## Example

What probe [`af:crossref:probe:deep-offset`](../../probes/crossref/deep-offset.yaml) sends (prod) and what it checks in the answer.

```http
GET https://api.crossref.org/works?offset=10001&rows=1
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 400
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:crossref:probe:deep-offset` (declarative, [source](../../probes/crossref/deep-offset.yaml))

Observations: none from reporters yet.

## Related errors

- [GET /works with rows above 1000 returns HTTP 400 with {"status": "failed", "message": \[{"type": ...}\]}: message is an array of validation errors, not a string.](works-rows-over-1000-400.md) · GET /works · HTTP 400

## Machine access

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://api.crossref.org/works"},"error":{"status":400}}'
```

YAML: [facts/crossref/works-deep-offset-400.yaml](../../facts/crossref/works-deep-offset-400.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
