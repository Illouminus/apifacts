# `Resource not found.`

**Crossref REST API · GET /works/{prefix}/{suffix} · HTTP 404**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-26 · 847 confirmations from 1 vantage

> GET /works/{doi} for a DOI Crossref does not know returns HTTP 404 with the text/plain body "Resource not found.", not the JSON message envelope.

## What to do

1. No client-side fix known (by design).

## Example

What probe [`af:crossref:probe:work-not-found`](../../probes/crossref/work-not-found.yaml) sends (prod) and what it checks in the answer.

```http
GET https://api.crossref.org/works/10.5555/agentfacts-no-such-doi
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 404
Content-Type: <matches ^text/plain>

body contains "Resource not found."
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:crossref:probe:work-not-found` (declarative, [source](../../probes/crossref/work-not-found.yaml))

Observations: none from reporters yet.

## Related errors

- [`Resource not found.`](journal-not-found-404-plain-text.md) · GET /journals/{issn} · HTTP 404

## Machine access

Match signature (what `check()` matches): `resource not found.`

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://api.crossref.org/works/{prefix}/{suffix}"},"error":{"status":404,"body_excerpt":"resource not found."}}'
```

YAML: [facts/crossref/work-not-found-404-plain-text.yaml](../../facts/crossref/work-not-found-404-plain-text.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
