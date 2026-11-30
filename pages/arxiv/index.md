# arXiv API

Hosts: `export.arxiv.org` · 3 facts

## Error meanings

- ✅ verified:server:prod · [GET /api/query?id_list=... with a malformed arXiv id returns HTTP 400 with an Atom feed (application/atom+xml), not JSON: the error is one feed entry whose title is Error and whose summary names the bad id.](bad-id-400-atom-error.md) · GET /api/query · env prod

## Silent behavior

- ✅ verified:server:prod · [GET /api/query always answers application/atom+xml; asking for JSON (format=json, Accept: application/json) still gets Atom.](atom-only-no-json.md) · GET /api/query · env prod
- ✅ verified:server:prod · [GET /api/query with a search_query that matches nothing returns HTTP 200 with an Atom feed of zero entries and opensearch:totalResults 0, not a 404.](no-match-empty-feed-200.md) · GET /api/query · env prod

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
