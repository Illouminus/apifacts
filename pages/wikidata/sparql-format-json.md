# GET /sparql?query=...&format=json returns application/sparql-results+json where every binding value is a string inside {type, value}: the integer 1 comes back as "1".

**Wikidata Query Service (SPARQL) · GET /sparql · HTTP 200**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-11-30 · 1 confirmation from 1 vantage

## What to do

1. No client-side fix known (by design).

## Example

What probe [`af:wikidata:probe:format-json`](../../probes/wikidata/format-json.yaml) sends (prod) and what it checks in the answer.

```http
GET https://query.wikidata.org/sparql?query=SELECT+%3Fx+WHERE+%7B+BIND%281+AS+%3Fx%29+%7D&format=json
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 200
Content-Type: <matches ^application/sparql-results\+json>

{
  "results": {
    "bindings": [
      {
        "x": {
          "value": "1"
        }
      }
    ]
  }
}
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:wikidata:probe:format-json` (declarative, [source](../../probes/wikidata/format-json.yaml))

Observations: none from reporters yet.

## Related errors

- [GET /sparql with a malformed query returns HTTP 400 with a text/plain body that is a Java stack trace (org.openrdf.query.MalformedQueryException, several KB), even when format=json is asked.](sparql-syntax-error-400-java-trace.md) · GET /sparql · HTTP 400

## Machine access

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://query.wikidata.org/sparql"},"error":{"status":200}}'
```

YAML: [facts/wikidata/sparql-format-json.yaml](../../facts/wikidata/sparql-format-json.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
