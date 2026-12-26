# GET /api/query?id_list=... with a malformed arXiv id returns HTTP 400 with an Atom feed (application/atom+xml), not JSON: the error is one feed entry whose title is Error and whose summary names the bad id.

**arXiv API · GET /api/query · HTTP 400**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-25 · 270 confirmations from 1 vantage

## What to do

1. No client-side fix known (by design).

## Example

What probe [`af:arxiv:probe:bad-id`](../../probes/arxiv/bad-id.yaml) sends (prod) and what it checks in the answer.

```http
GET https://export.arxiv.org/api/query?id_list=agentfacts-not-an-id
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 400
Content-Type: <matches ^application/atom\+xml>

body contains "<title>Error</title>"
body contains "agentfacts-not-an-id"
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:arxiv:probe:bad-id` (declarative, [source](../../probes/arxiv/bad-id.yaml))

Observations: none from reporters yet.

## Machine access

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://export.arxiv.org/api/query"},"error":{"status":400}}'
```

YAML: [facts/arxiv/bad-id-400-atom-error.yaml](../../facts/arxiv/bad-id-400-atom-error.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
