# Wikidata Query Service (SPARQL)

Hosts: `query.wikidata.org` · 3 facts

## Error meanings

- ✅ verified:server:prod · [GET /sparql with a malformed query returns HTTP 400 with a text/plain body that is a Java stack trace (org.openrdf.query.MalformedQueryException, several KB), even when format=json is asked.](sparql-syntax-error-400-java-trace.md) · GET /sparql · env prod

## Silent behavior

- ✅ verified:server:prod · [GET /sparql?query=... without a format parameter or Accept header returns application/sparql-results+xml, not JSON.](sparql-default-format-xml.md) · GET /sparql · env prod
- ✅ verified:server:prod · [GET /sparql?query=...&format=json returns application/sparql-results+json where every binding value is a string inside {type, value}: the integer 1 comes back as "1".](sparql-format-json.md) · GET /sparql · env prod

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
