# `Resource not found.`

**Crossref REST API · GET /journals/{issn} · HTTP 404**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-26 · 847 confirmations from 1 vantage

> GET /journals/{issn} for an unknown ISSN returns HTTP 404 with the text/plain body "Resource not found.", not JSON.

## What to do

1. No client-side fix known (by design).

## Example

What probe [`af:crossref:probe:journal-not-found`](../../probes/crossref/journal-not-found.yaml) sends (prod) and what it checks in the answer.

```http
GET https://api.crossref.org/journals/0000-0000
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

Probe `af:crossref:probe:journal-not-found` (declarative, [source](../../probes/crossref/journal-not-found.yaml))

Observations: none from reporters yet.

## Related errors

- [`Resource not found.`](work-not-found-404-plain-text.md) · GET /works/{prefix}/{suffix} · HTTP 404

## Machine access

Match signature (what `check()` matches): `resource not found.`

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://api.crossref.org/journals/{issn}"},"error":{"status":404,"body_excerpt":"resource not found."}}'
```

YAML: [facts/crossref/journal-not-found-404-plain-text.yaml](../../facts/crossref/journal-not-found-404-plain-text.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
