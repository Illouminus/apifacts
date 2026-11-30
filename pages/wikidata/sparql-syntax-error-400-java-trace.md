# GET /sparql with a malformed query returns HTTP 400 with a text/plain body that is a Java stack trace (org.openrdf.query.MalformedQueryException, several KB), even when format=json is asked.

**Wikidata Query Service (SPARQL) · GET /sparql · HTTP 400**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-11-30 · 1 confirmation from 1 vantage

## What to do

1. No client-side fix known (by design).

## Example

What probe [`af:wikidata:probe:syntax-error-400`](../../probes/wikidata/syntax-error-400.yaml) sends (prod) and what it checks in the answer.

```http
GET https://query.wikidata.org/sparql?query=SELECT+%2A+WHERE+%7B+%3Fs+%3Fp+%7D&format=json
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 400
Content-Type: <matches ^text/plain>

body contains "MalformedQueryException"
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:wikidata:probe:syntax-error-400` (declarative, [source](../../probes/wikidata/syntax-error-400.yaml))

Observations: none from reporters yet.

## Machine access

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://query.wikidata.org/sparql"},"error":{"status":400}}'
```

YAML: [facts/wikidata/sparql-syntax-error-400-java-trace.yaml](../../facts/wikidata/sparql-syntax-error-400-java-trace.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
