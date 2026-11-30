# Hacker News API (Firebase)

Hosts: `hacker-news.firebaseio.com` · 4 facts

## Error meanings

- ✅ verified:server:prod · [GET /v0/item/{id}.json for an item id that does not exist returns HTTP 200 with the JSON body null, not a 404.](item-not-found-200-null.md) · GET /v0/item/{id} · env prod
- ✅ verified:server:prod · [GET /v0/user/{id}.json for a user that does not exist returns HTTP 200 with the JSON body null, not a 404.](user-not-found-200-null.md) · GET /v0/user/{id} · env prod

## Silent behavior

- ✅ verified:server:prod · [GET /v0/item/{id} without the .json suffix returns HTTP 301 to the Firebase console (console.firebase.google.com), an HTML page, not the item.](item-without-json-suffix-301-console.md) · GET /v0/item/{id} · env prod

## Pagination

- ✅ verified:server:prod · [GET /v0/topstories.json returns at most 500 item ids, with no paging parameter to get more.](topstories-capped-500.md) · GET /v0/topstories.json · env prod

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
