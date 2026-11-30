# crates.io (Rust package registry)

Hosts: `crates.io`, `index.crates.io` · 6 facts

## Error meanings

- ✅ verified:server:prod · [GET /api/v1/crates/{crate} for a crate that does not exist returns HTTP 404 with {"errors": \[{"detail": "crate \`\<name\>\` does not exist"}\]}: the message is in errors\[0\].detail, there is no code field.](crate-not-found-404.md) · GET /api/v1/crates/{crate} · env prod
- ✅ verified:server:prod · [`Not Found`](crate-trailing-slash-404.md) · GET /api/v1/crates/{crate}/ · env prod
- ✅ verified:server:prod · [GET /api/v1/crates/{crate}/{version} for a version the crate does not have returns HTTP 404 with errors\[0\].detail "crate \`\<name\>\` does not have a version \`\<version\>\`".](version-not-found-404.md) · GET /api/v1/crates/{crate}/{version} · env prod

## Silent behavior

- ✅ verified:server:prod · [GET /api/v1/crates/{crate} matches the name case-insensitively (Serde answers as serde) with HTTP 200 and no redirect; crate.name in the body carries the canonical name.](crate-name-case-insensitive.md) · GET /api/v1/crates/{crate} · env prod
- ✅ verified:server:prod · [GET /api/v1/crates/{crate} treats - and \_ as the same character: serde-json answers HTTP 200 with the crate serde_json (crate.name), no redirect.](crate-name-dash-underscore-same.md) · GET /api/v1/crates/{crate} · env prod

## Pagination

- ✅ verified:server:prod · [`cannot request more than 100 items`](search-per-page-over-100-400.md) · GET /api/v1/crates · env prod

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
