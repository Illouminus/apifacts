# GET /api/query with a search_query that matches nothing returns HTTP 200 with an Atom feed of zero entries and opensearch:totalResults 0, not a 404.

**arXiv API · GET /api/query · HTTP 200**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-26 · 263 confirmations from 1 vantage

## What to do

1. No client-side fix known (by design).

## Example

What probe [`af:arxiv:probe:no-match-empty-feed`](../../probes/arxiv/no-match-empty-feed.yaml) sends (prod) and what it checks in the answer.

```http
GET https://export.arxiv.org/api/query?search_query=ti:agentfactsnosuchword&max_results=1
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 200

body contains ">0</opensearch:totalResults>"
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:arxiv:probe:no-match-empty-feed` (declarative, [source](../../probes/arxiv/no-match-empty-feed.yaml))

Observations: none from reporters yet.

## Related errors

- [GET /api/query?id_list=... with a malformed arXiv id returns HTTP 400 with an Atom feed (application/atom+xml), not JSON: the error is one feed entry whose title is Error and whose summary names the bad id.](bad-id-400-atom-error.md) · GET /api/query · HTTP 400

## Machine access

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://export.arxiv.org/api/query"},"error":{"status":200}}'
```

YAML: [facts/arxiv/no-match-empty-feed-200.yaml](../../facts/arxiv/no-match-empty-feed-200.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
