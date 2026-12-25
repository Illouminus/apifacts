# `authentication required`

**Docker Hub registry · GET /v2/ · HTTP 401 `UNAUTHORIZED`**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-25 · 815 confirmations from 1 vantage

> GET /v2/ on registry-1.docker.io without a token returns HTTP 401 {"errors": \[{"code": "UNAUTHORIZED", ...}\]} with WWW-Authenticate: Bearer realm="https://auth.docker.io/token",service="registry.docker.io": even anonymous reads need a token fetched from that realm first.

## What to do

1. No client-side fix known (by design).

## Example

What probe [`af:docker-hub:probe:base-401-challenge`](../../probes/docker-hub/base-401-challenge.yaml) sends (prod) and what it checks in the answer.

```http
GET https://registry-1.docker.io/v2/
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 401
WWW-Authenticate: <matches ^Bearer realm="https://auth\.docker\.io/token">

{
  "errors": [
    {
      "code": "UNAUTHORIZED",
      "message": "authentication required"
    }
  ]
}
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:docker-hub:probe:base-401-challenge` (declarative, [source](../../probes/docker-hub/base-401-challenge.yaml))

Observations: none from reporters yet.

## Related errors

- [`authentication required`](manifest-401-names-pull-scope.md) · GET /v2/{namespace}/{repository}/manifests/{reference} · HTTP 401 `UNAUTHORIZED`
- [`authentication required`](missing-repository-401-not-404.md) · GET /v2/{namespace}/{repository}/manifests/{reference} · HTTP 401 `UNAUTHORIZED`
- [GET /v2/{name}/manifests/{reference} with a bare official image name (alpine) is not expanded to library/alpine: the 401 challenge asks for scope repository:alpine:pull. The docker CLI adds library/ itself; raw HTTP clients must request /v2/library/{name}/....](short-name-not-expanded-to-library.md) · GET /v2/{repository}/manifests/{reference} · HTTP 401 `UNAUTHORIZED`

## Machine access

Match signature (what `check()` matches): `authentication required`

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://registry-1.docker.io/v2/"},"error":{"status":401,"body_excerpt":"authentication required"}}'
```

YAML: [facts/docker-hub/base-401-bearer-challenge.yaml](../../facts/docker-hub/base-401-bearer-challenge.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
