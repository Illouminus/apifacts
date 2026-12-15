# `Unable to geocode`

**OpenStreetMap Nominatim · GET /reverse · HTTP 200**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-15 · 254 confirmations from 1 vantage

> GET /reverse?format=json for a point with no address (open ocean) returns HTTP 200 with {"error": "Unable to geocode"}: a string error field, not an HTTP error.

## What to do

1. No client-side fix known (by design).

## Example

What probe [`af:nominatim:probe:reverse-in-ocean`](../../probes/nominatim/reverse-in-ocean.yaml) sends (prod) and what it checks in the answer.

```http
GET https://nominatim.openstreetmap.org/reverse?lat=0&lon=-30&format=json
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 200

{
  "error": "Unable to geocode"
}
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:nominatim:probe:reverse-in-ocean` (declarative, [source](../../probes/nominatim/reverse-in-ocean.yaml))

Observations: none from reporters yet.

## Related errors

- [`Parameter 'lat' missing.`](reverse-missing-param-400.md) · GET /reverse · HTTP 400

## Machine access

Match signature (what `check()` matches): `unable to geocode`

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://nominatim.openstreetmap.org/reverse"},"error":{"status":200,"body_excerpt":"unable to geocode"}}'
```

YAML: [facts/nominatim/reverse-no-result-200-error.yaml](../../facts/nominatim/reverse-no-result-200-error.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
