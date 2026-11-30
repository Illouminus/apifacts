# Open-Meteo

Hosts: `api.open-meteo.com` · 4 facts

## Error meanings

- ✅ verified:server:prod · [GET /v1/forecast with forecast_days above 16 returns HTTP 400 with error true and a reason about the forecast days range, not a clamp to 16.](forecast-days-over-16-400.md) · GET /v1/forecast · env prod
- ✅ verified:server:prod · [GET /v1/forecast with a latitude outside -90..90 returns HTTP 400 with {"error": true, "reason": "Latitude must be in range of -90 to 90°. Given: ..."}: error is a boolean and the message is in reason.](latitude-out-of-range-400.md) · GET /v1/forecast · env prod
- ✅ verified:server:prod · [GET /v1/forecast with an unknown hourly or daily variable name returns HTTP 400 with error true and a reason naming the variable; the whole request fails, not just that variable.](unknown-variable-400.md) · GET /v1/forecast · env prod

## Silent behavior

- ✅ verified:server:prod · [GET /v1/forecast with only latitude and longitude returns HTTP 200 with location metadata and no hourly or daily data: variables must be listed explicitly.](no-variables-200-empty.md) · GET /v1/forecast · env prod

---

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · apifacts registry · This page is generated; edit the YAML, not the page.
