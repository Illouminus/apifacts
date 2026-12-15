# GET /v0/topstories.json returns at most 500 item ids, with no paging parameter to get more.

**Hacker News API (Firebase) · GET /v0/topstories.json · HTTP 200**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-15 · 481 confirmations from 1 vantage

## What to do

1. No client-side fix known (by design).

## Example

What probe [`af:hacker-news:probe:topstories-cap`](../../probes/hacker-news/topstories-cap.yaml) sends (prod) and what it checks in the answer.

```http
GET https://hacker-news.firebaseio.com/v0/topstories.json
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 200
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:hacker-news:probe:topstories-cap` (declarative, [source](../../probes/hacker-news/topstories-cap.yaml))

Observations: none from reporters yet.

## Machine access

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://hacker-news.firebaseio.com/v0/topstories.json"},"error":{"status":200}}'
```

YAML: [facts/hacker-news/topstories-capped-500.yaml](../../facts/hacker-news/topstories-capped-500.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
