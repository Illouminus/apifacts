# `Parameter 'lat' missing.`

**OpenStreetMap Nominatim · GET /reverse · HTTP 400**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-26 · 444 confirmations from 1 vantage

> GET /reverse without lat returns HTTP 400 with {"error": {"code": 400, "message": "Parameter 'lat' missing."}}.

## What to do

1. No client-side fix known (by design).

## Example

What probe [`af:nominatim:probe:reverse-missing-lat`](../../probes/nominatim/reverse-missing-lat.yaml) sends (prod) and what it checks in the answer.

```http
GET https://nominatim.openstreetmap.org/reverse?lon=2.35&format=json
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 400

{
  "error": {
    "message": "Parameter 'lat' missing."
  }
}
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:nominatim:probe:reverse-missing-lat` (declarative, [source](../../probes/nominatim/reverse-missing-lat.yaml))

Observations: none from reporters yet.

## Machine access

Match signature (what `check()` matches): `parameter 'lat' missing.`

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://nominatim.openstreetmap.org/reverse"},"error":{"status":400,"body_excerpt":"parameter '\''lat'\'' missing."}}'
```

YAML: [facts/nominatim/reverse-missing-param-400.yaml](../../facts/nominatim/reverse-missing-param-400.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
