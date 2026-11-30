# Docker Hub registry

Hosts: `registry-1.docker.io` · 4 facts

## Error meanings

- ✅ verified:server:prod · [`authentication required`](missing-repository-401-not-404.md) · GET /v2/{namespace}/{repository}/manifests/{reference} · env prod

## Silent behavior

- ✅ verified:server:prod · [GET /v2/{name}/manifests/{reference} with a bare official image name (alpine) is not expanded to library/alpine: the 401 challenge asks for scope repository:alpine:pull. The docker CLI adds library/ itself; raw HTTP clients must request /v2/library/{name}/....](short-name-not-expanded-to-library.md) · GET /v2/{repository}/manifests/{reference} · env prod

## Auth quirks

- ✅ verified:server:prod · [`authentication required`](base-401-bearer-challenge.md) · GET /v2/ · env prod
- ✅ verified:server:prod · [`authentication required`](manifest-401-names-pull-scope.md) · GET /v2/{namespace}/{repository}/manifests/{reference} · env prod

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
