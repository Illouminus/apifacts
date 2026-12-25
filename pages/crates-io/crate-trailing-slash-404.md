# `Not Found`

**crates.io (Rust package registry) · GET /api/v1/crates/{crate}/ · HTTP 404**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-25 · 815 confirmations from 1 vantage

> GET /api/v1/crates/{crate}/ with a trailing slash returns HTTP 404 {"errors": \[{"detail": "Not Found"}\]} even for an existing crate, not a redirect.

## What to do

1. Call GET /api/v1/crates/{crate} instead.

## Example

What probe [`af:crates-io:probe:crate-trailing-slash`](../../probes/crates-io/crate-trailing-slash.yaml) sends (prod) and what it checks in the answer.

```http
GET https://crates.io/api/v1/crates/serde/
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 404

{
  "errors": [
    {
      "detail": "Not Found"
    }
  ]
}
```

## In your code

Fix 1:

```python
response = client.request("GET", f"/api/v1/crates/{crate}")
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:crates-io:probe:crate-trailing-slash` (declarative, [source](../../probes/crates-io/crate-trailing-slash.yaml))

Observations: none from reporters yet.

## Related errors

- [GET /api/v1/crates/{crate} for a crate that does not exist returns HTTP 404 with {"errors": \[{"detail": "crate \`\<name\>\` does not exist"}\]}: the message is in errors\[0\].detail, there is no code field.](crate-not-found-404.md) · GET /api/v1/crates/{crate} · HTTP 404
- [GET /api/v1/crates/{crate}/{version} for a version the crate does not have returns HTTP 404 with errors\[0\].detail "crate \`\<name\>\` does not have a version \`\<version\>\`".](version-not-found-404.md) · GET /api/v1/crates/{crate}/{version} · HTTP 404

## Machine access

Match signature (what `check()` matches): `not found`

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://crates.io/api/v1/crates/{crate}/"},"error":{"status":404,"body_excerpt":"not found"}}'
```

YAML: [facts/crates-io/crate-trailing-slash-404.yaml](../../facts/crates-io/crate-trailing-slash-404.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
