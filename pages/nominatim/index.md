# OpenStreetMap Nominatim

Hosts: `nominatim.openstreetmap.org` · 4 facts

## Error meanings

- ✅ verified:server:prod · [`Parameter 'lat' missing.`](reverse-missing-param-400.md) · GET /reverse · env prod

## Silent behavior

- ✅ verified:server:prod · [`Unable to geocode`](reverse-no-result-200-error.md) · GET /reverse · env prod
- ✅ verified:server:prod · [GET /search?format=json for a query that matches nothing returns HTTP 200 with an empty JSON array \[\], not a 404 or an error object.](search-no-match-empty-array.md) · GET /search · env prod
- ✅ verified:server:prod · [GET /search without a format parameter returns HTTP 302 to the HTML search page (ui/search.html), not JSON results.](search-without-format-302-html.md) · GET /search · env prod

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
