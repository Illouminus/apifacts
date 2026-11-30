# GET /api/v1/crates/{crate} matches the name case-insensitively (Serde answers as serde) with HTTP 200 and no redirect; crate.name in the body carries the canonical name.

**crates.io (Rust package registry) · GET /api/v1/crates/{crate} · HTTP 200**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-11-30 · 1 confirmation from 1 vantage

## What to do

1. No client-side fix known (by design).

## Example

What probe [`af:crates-io:probe:crate-name-case`](../../probes/crates-io/crate-name-case.yaml) sends (prod) and what it checks in the answer.

Step 1 → HTTP 200:

```http
GET https://crates.io/api/v1/crates/Serde
```

Step 2 → HTTP 200:

```http
GET https://crates.io/api/v1/crates/serde_json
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

Probe `af:crates-io:probe:crate-name-case` (declarative, [source](../../probes/crates-io/crate-name-case.yaml))

Observations: none from reporters yet.

## Related errors

- [GET /api/v1/crates/{crate} for a crate that does not exist returns HTTP 404 with {"errors": \[{"detail": "crate \`\<name\>\` does not exist"}\]}: the message is in errors\[0\].detail, there is no code field.](crate-not-found-404.md) · GET /api/v1/crates/{crate} · HTTP 404

## Machine access

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://crates.io/api/v1/crates/{crate}"},"error":{"status":200}}'
```

YAML: [facts/crates-io/crate-name-case-insensitive.yaml](../../facts/crates-io/crate-name-case-insensitive.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
