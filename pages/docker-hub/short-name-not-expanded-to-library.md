# GET /v2/{name}/manifests/{reference} with a bare official image name (alpine) is not expanded to library/alpine: the 401 challenge asks for scope repository:alpine:pull. The docker CLI adds library/ itself; raw HTTP clients must request /v2/library/{name}/....

**Docker Hub registry · GET /v2/{repository}/manifests/{reference} · HTTP 401 `UNAUTHORIZED`**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-25 · 814 confirmations from 1 vantage

## What to do

1. No client-side fix known (by design).

## Example

What probe [`af:docker-hub:probe:short-name-no-library`](../../probes/docker-hub/short-name-no-library.yaml) sends (prod) and what it checks in the answer.

```http
GET https://registry-1.docker.io/v2/alpine/manifests/latest
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 401
WWW-Authenticate: <matches scope="repository:alpine:pull">

{
  "errors": [
    {
      "message": "authentication required"
    }
  ]
}
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:docker-hub:probe:short-name-no-library` (declarative, [source](../../probes/docker-hub/short-name-no-library.yaml))

Observations: none from reporters yet.

## Related errors

- [`authentication required`](base-401-bearer-challenge.md) · GET /v2/ · HTTP 401 `UNAUTHORIZED`
- [`authentication required`](manifest-401-names-pull-scope.md) · GET /v2/{namespace}/{repository}/manifests/{reference} · HTTP 401 `UNAUTHORIZED`
- [`authentication required`](missing-repository-401-not-404.md) · GET /v2/{namespace}/{repository}/manifests/{reference} · HTTP 401 `UNAUTHORIZED`

## Machine access

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://registry-1.docker.io/v2/{repository}/manifests/{reference}"},"error":{"status":401}}'
```

YAML: [facts/docker-hub/short-name-not-expanded-to-library.yaml](../../facts/docker-hub/short-name-not-expanded-to-library.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
