# GET /v0/user/{id}.json for a user that does not exist returns HTTP 200 with the JSON body null, not a 404.

**Hacker News API (Firebase) · GET /v0/user/{id} · HTTP 200**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-26 · 847 confirmations from 1 vantage

## What to do

1. No client-side fix known (by design).

## Example

What probe [`af:hacker-news:probe:user-not-found-null`](../../probes/hacker-news/user-not-found-null.yaml) sends (prod) and what it checks in the answer.

```http
GET https://hacker-news.firebaseio.com/v0/user/agentfactsnosuchuser.json
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 200

body contains "null"
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:hacker-news:probe:user-not-found-null` (declarative, [source](../../probes/hacker-news/user-not-found-null.yaml))

Observations: none from reporters yet.

## Machine access

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://hacker-news.firebaseio.com/v0/user/{id}"},"error":{"status":200}}'
```

YAML: [facts/hacker-news/user-not-found-200-null.yaml](../../facts/hacker-news/user-not-found-200-null.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
