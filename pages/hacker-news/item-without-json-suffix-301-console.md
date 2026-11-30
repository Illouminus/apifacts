# GET /v0/item/{id} without the .json suffix returns HTTP 301 to the Firebase console (console.firebase.google.com), an HTML page, not the item.

**Hacker News API (Firebase) · GET /v0/item/{id} · HTTP 301**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-11-30 · 1 confirmation from 1 vantage

## What to do

1. No client-side fix known (by design).

## Example

What probe [`af:hacker-news:probe:item-without-json-suffix`](../../probes/hacker-news/item-without-json-suffix.yaml) sends (prod) and what it checks in the answer.

```http
GET https://hacker-news.firebaseio.com/v0/item/8863
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 301
Location: <matches ^https://console\.firebase\.google\.com/>
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:hacker-news:probe:item-without-json-suffix` (declarative, [source](../../probes/hacker-news/item-without-json-suffix.yaml))

Observations: none from reporters yet.

## Machine access

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://hacker-news.firebaseio.com/v0/item/{id}"},"error":{"status":301}}'
```

YAML: [facts/hacker-news/item-without-json-suffix-301-console.yaml](../../facts/hacker-news/item-without-json-suffix-301-console.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
