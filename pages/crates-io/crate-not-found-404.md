# GET /api/v1/crates/{crate} for a crate that does not exist returns HTTP 404 with {"errors": \[{"detail": "crate \`\<name\>\` does not exist"}\]}: the message is in errors\[0\].detail, there is no code field.

**crates.io (Rust package registry) · GET /api/v1/crates/{crate} · HTTP 404**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-15 · 172 confirmations from 1 vantage

## What to do

1. No client-side fix known (by design).

## Example

What probe [`af:crates-io:probe:crate-not-found`](../../probes/crates-io/crate-not-found.yaml) sends (prod) and what it checks in the answer.

```http
GET https://crates.io/api/v1/crates/agent-facts-probe-no-such-crate
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 404

{
  "errors": [
    {
      "detail": "crate `agent-facts-probe-no-such-crate` does not exist"
    }
  ]
}
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:crates-io:probe:crate-not-found` (declarative, [source](../../probes/crates-io/crate-not-found.yaml))

Observations: none from reporters yet.

## Related errors

- [`Not Found`](crate-trailing-slash-404.md) · GET /api/v1/crates/{crate}/ · HTTP 404
- [GET /api/v1/crates/{crate}/{version} for a version the crate does not have returns HTTP 404 with errors\[0\].detail "crate \`\<name\>\` does not have a version \`\<version\>\`".](version-not-found-404.md) · GET /api/v1/crates/{crate}/{version} · HTTP 404

## Machine access

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://crates.io/api/v1/crates/{crate}"},"error":{"status":404}}'
```

YAML: [facts/crates-io/crate-not-found-404.yaml](../../facts/crates-io/crate-not-found-404.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
