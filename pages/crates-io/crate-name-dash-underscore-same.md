# GET /api/v1/crates/{crate} treats - and \_ as the same character: serde-json answers HTTP 200 with the crate serde_json (crate.name), no redirect.

**crates.io (Rust package registry) · GET /api/v1/crates/{crate} · HTTP 200**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-24 · 277 confirmations from 1 vantage

## What to do

1. No client-side fix known (by design).

## Example

What probe [`af:crates-io:probe:crate-dash-underscore`](../../probes/crates-io/crate-dash-underscore.yaml) sends (prod) and what it checks in the answer.

```http
GET https://crates.io/api/v1/crates/serde-json
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 200

{
  "crate": {
    "name": "serde_json"
  }
}
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:crates-io:probe:crate-dash-underscore` (declarative, [source](../../probes/crates-io/crate-dash-underscore.yaml))

Observations: none from reporters yet.

## Related errors

- [GET /api/v1/crates/{crate} for a crate that does not exist returns HTTP 404 with {"errors": \[{"detail": "crate \`\<name\>\` does not exist"}\]}: the message is in errors\[0\].detail, there is no code field.](crate-not-found-404.md) · GET /api/v1/crates/{crate} · HTTP 404

## Machine access

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://crates.io/api/v1/crates/{crate}"},"error":{"status":200}}'
```

YAML: [facts/crates-io/crate-name-dash-underscore-same.yaml](../../facts/crates-io/crate-name-dash-underscore-same.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
