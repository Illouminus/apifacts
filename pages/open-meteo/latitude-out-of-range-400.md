# GET /v1/forecast with a latitude outside -90..90 returns HTTP 400 with {"error": true, "reason": "Latitude must be in range of -90 to 90°. Given: ..."}: error is a boolean and the message is in reason.

**Open-Meteo · GET /v1/forecast · HTTP 400**

Status: ✅ verified:server:prod · first seen 2026-11-30 · last confirmed 2026-12-15 · 131 confirmations from 1 vantage

## What to do

1. No client-side fix known (by design).

## Example

What probe [`af:open-meteo:probe:latitude-out-of-range`](../../probes/open-meteo/latitude-out-of-range.yaml) sends (prod) and what it checks in the answer.

```http
GET https://api.open-meteo.com/v1/forecast?latitude=999&longitude=2.35
```

Response (only what the probe asserts; other fields omitted):

```http
HTTP 400

{
  "error": true,
  "reason": "…Latitude must be in range…"
}
```

## Dimensions

env: prod · plan: any · region: any · account_state: anonymous

## Evidence

Probe `af:open-meteo:probe:latitude-out-of-range` (declarative, [source](../../probes/open-meteo/latitude-out-of-range.yaml))

Observations: none from reporters yet.

## Related errors

- [GET /v1/forecast with forecast_days above 16 returns HTTP 400 with error true and a reason about the forecast days range, not a clamp to 16.](forecast-days-over-16-400.md) · GET /v1/forecast · HTTP 400
- [GET /v1/forecast with an unknown hourly or daily variable name returns HTTP 400 with error true and a reason naming the variable; the whole request fails, not just that variable.](unknown-variable-400.md) · GET /v1/forecast · HTTP 400

## Machine access

```sh
curl -s https://apifacts.dev/v0/check \
  -H 'content-type: application/json' \
  -d '{"target":{"method":"GET","url":"https://api.open-meteo.com/v1/forecast"},"error":{"status":400}}'
```

YAML: [facts/open-meteo/latitude-out-of-range-400.yaml](../../facts/open-meteo/latitude-out-of-range-400.yaml)

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
