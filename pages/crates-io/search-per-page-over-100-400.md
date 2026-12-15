# `cannot request more than 100 items`

**crates.io (Rust package registry) · GET /api/v1/crates · HTTP 400**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-15 · 481 confirmations from 1 vantage

> GET /api/v1/crates with per_page above 100 returns HTTP 400 with errors\[0\].detail "cannot request more than 100 items" instead of clamping to 100.

## What to do

1. Set query parameter per_page to 100.

## Example

What probe [`af:crates-io:probe:search-per-page-cap`](../../probes/crates-io/search-per-page-cap.yaml) sends (prod) and what it checks in the answer.

```http
GET https://crates.io/api/v1/crates?q=serde&per_page=101
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 400

{
  "errors": [
    {
      "detail": "cannot request more than 100 items"
    }
  ]
}
```

## In your code

Fix 1:

```python
params["per_page"] = "100"
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:crates-io:probe:search-per-page-cap` (declarative, [source](../../probes/crates-io/search-per-page-cap.yaml))

Observations: none from reporters yet.

## Machine access

Match signature (what `check()` matches): `cannot request more than 100 items`

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://crates.io/api/v1/crates"},"error":{"status":400,"body_excerpt":"cannot request more than 100 items"}}'
```

YAML: [facts/crates-io/search-per-page-over-100-400.yaml](../../facts/crates-io/search-per-page-over-100-400.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
