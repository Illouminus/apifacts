# RubyGems.org

Hosts: `rubygems.org` · 5 facts

## Error meanings

- ✅ verified:server:prod · [`This rubygem could not be found.`](gem-not-found-404-plain-text.md) · GET /api/v1/gems/{gem} · env prod
- ✅ verified:server:prod · [`This rubygem could not be found.`](versions-not-found-404-plain-text.md) · GET /api/v1/versions/{gem} · env prod

## Silent behavior

- ✅ verified:server:prod · [GET /api/v1/gems/{gem} without the documented .json suffix also returns HTTP 200 with application/json, the same document as /api/v1/gems/{gem}.json.](gem-json-suffix-optional.md) · GET /api/v1/gems/{gem} · env prod
- ✅ verified:server:prod · [GET /api/v1/versions/{gem}/latest.json for a gem that does not exist returns HTTP 200 with {"version": "unknown"}, not a 404: check the version value.](latest-version-unknown-200.md) · GET /api/v1/versions/{gem}/latest.json · env prod

## Pagination

- ✅ verified:server:prod · [GET /api/v1/search.json returns at most 30 gems per page and ignores per_page (per_page=100 still gives 30); page through with the page parameter.](search-ignores-per-page.md) · GET /api/v1/search.json · env prod

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
