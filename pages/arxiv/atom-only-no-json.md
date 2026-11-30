# GET /api/query always answers application/atom+xml; there is no JSON output format to ask for.

**arXiv API · GET /api/query · HTTP 200**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-11-30 · 1 confirmation from 1 vantage

## What to do

1. No client-side fix known (by design).

## Example

What probe [`af:arxiv:probe:content-type-atom`](../../probes/arxiv/content-type-atom.yaml) sends (prod) and what it checks in the answer.

```http
GET https://export.arxiv.org/api/query?id_list=1706.03762
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 200
Content-Type: <matches ^application/atom\+xml>
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:arxiv:probe:content-type-atom` (declarative, [source](../../probes/arxiv/content-type-atom.yaml))

Observations: none from reporters yet.

## Related errors

- [GET /api/query?id_list=... with a malformed arXiv id returns HTTP 400 with an Atom feed (application/atom+xml), not JSON: the error is one feed entry whose title is Error and whose summary names the bad id.](bad-id-400-atom-error.md) · GET /api/query · HTTP 400

## Machine access

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://export.arxiv.org/api/query"},"error":{"status":200}}'
```

YAML: [facts/arxiv/atom-only-no-json.yaml](../../facts/arxiv/atom-only-no-json.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
