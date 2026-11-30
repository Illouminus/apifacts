# Crossref REST API

Hosts: `api.crossref.org` · 4 facts

## Error meanings

- ✅ verified:server:prod · [`Resource not found.`](journal-not-found-404-plain-text.md) · GET /journals/{issn} · env prod
- ✅ verified:server:prod · [`Resource not found.`](work-not-found-404-plain-text.md) · GET /works/{prefix}/{suffix} · env prod

## Pagination

- ✅ verified:server:prod · [GET /works with offset above 10000 returns HTTP 400: deep paging needs the cursor parameter (cursor=\* then next-cursor) instead of offset.](works-deep-offset-400.md) · GET /works · env prod
- ✅ verified:server:prod · [GET /works with rows above 1000 returns HTTP 400 with {"status": "failed", "message": \[{"type": ...}\]}: message is an array of validation errors, not a string.](works-rows-over-1000-400.md) · GET /works · env prod

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
