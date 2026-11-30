# Wikipedia (MediaWiki Action API and Wikimedia REST API)

Hosts: `en.wikipedia.org` · 6 facts

## Error meanings

- ✅ verified:server:prod · [GET /w/api.php with an invalid parameter value (here an unknown action) returns HTTP 200, not 4xx: the failure is only in the MediaWiki-API-Error response header (badvalue) and in the JSON body {"error": {"code": "badvalue", ...}}.](action-api-errors-are-http-200.md) · GET /w/api.php · env prod
- ✅ verified:server:prod · [GET /api/rest_v1/page/summary/{title} for a page that does not exist returns HTTP 404 with a short application/json body carrying a type field.](rest-summary-not-found-404.md) · GET /api/rest_v1/page/summary/{title} · env prod

## Rate limits

- ✅ verified:server:prod · [GET /w/api.php with a maxlag parameter the replicas exceed returns HTTP 200, not 503: the error is in the JSON body (error.code maxlag) and the MediaWiki-API-Error header, with Retry-After: 5 and X-Database-Lag headers.](action-api-maxlag-http-200.md) · GET /w/api.php · env prod

## Silent behavior

- ✅ verified:server:prod · [GET /w/api.php without a format parameter returns HTTP 200 with Content-Type text/html (a pretty-printed HTML page), not JSON.](action-api-default-format-html.md) · GET /w/api.php · env prod
- ✅ verified:server:prod · [GET /w/api.php?action=query&titles=... for a page that does not exist returns HTTP 200, not 404: the page is listed with a missing flag (with formatversion=2, "missing": true in the pages array; by default an object keyed "-1" with "missing": "").](action-api-missing-page-200.md) · GET /w/api.php · env prod
- ✅ verified:server:prod · [GET /api/rest_v1/page/summary/{title} for a redirect title (UK) returns HTTP 200 with the summary of the target page (titles.canonical United_Kingdom), not a 3xx: compare titles.canonical with the requested title to detect it.](rest-summary-follows-redirects.md) · GET /api/rest_v1/page/summary/{title} · env prod

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
