"""A declared refusal of our key or vantage is `error`, never evidence (spec 04, `auth.refusals`).

Incident 2026-12-02..16: every keyed Gemini request answered 400 "User location is not supported
for the API use."; the runner counted it as `fail` and six facts went stale (agent-facts#142).
"""

from pathlib import Path

import pytest
from probe_builders import service_doc
from pydantic import ValidationError
from test_runner import Clock, fact, outcomes, pending, tick

from apifacts.probe.cli import _summary
from apifacts.schema import validator_for
from apifacts.schema.models import Service
from apifacts.schema.yamlio import load_yaml, plain

GEO = "User location is not supported for the API use."
REFUSALS = [
    {"status": 400, "reason": "vantage_blocked", "message": GEO},
    {"status": 401, "reason": "key_rejected", "message": "Invalid key."},
]
AUTH = {"kind": "bearer", "key_name": "acme-test", "env": "sandbox", "refusals": REFUSALS}
ROOT = Path(__file__).resolve().parents[2]


def _geo(httpserver, path="/v1/items"):
    httpserver.expect_request(path).respond_with_json(
        {"error": {"code": 400, "message": GEO, "status": "FAILED_PRECONDITION"}}, status=400)


def test_declared_refusal_on_a_keyed_step_is_an_error_and_leaves_the_fact(repo, httpserver):
    repo.service(auth=AUTH)
    repo.key()
    repo.probe()
    path = repo.fact()
    before = path.read_bytes()
    _geo(httpserver)
    clock = Clock()
    for _ in range(3):
        report = tick(repo, httpserver, clock=clock)
        assert outcomes(report) == {"items-list": "error"}
        assert report.refused == ["af:acme:probe:items-list"]
        clock.advance(300)
    assert path.read_bytes() == before
    assert fact(repo)["status"] == "verified:server:sandbox"
    assert pending(repo) is None  # no stale_counter step waits for the daily refresh
    line = repo.results()[-1]
    assert line["outcome"] == "error" and line["facts"] == [] and line["asserts"] == []
    assert line["detail"] == f"refused:vantage_blocked: step 1: 400 {GEO}"


def test_refusal_stops_the_run_before_later_steps(repo, httpserver):
    repo.service(auth=AUTH)
    repo.key()
    repo.probe(steps=[{"do": "http", "method": "GET", "path": "/v1/items"},
                      {"do": "http", "method": "GET", "path": "/v1/items/x"}])
    repo.fact()
    httpserver.expect_request("/v1/items").respond_with_json({"error": "Invalid key"}, status=401)
    report = tick(repo, httpserver)
    assert outcomes(report) == {"items-list": "error"}
    assert report.lines[0].detail.startswith("refused:key_rejected: step 1: 401")
    assert len(httpserver.log) == 1


def test_undeclared_answer_is_still_evidence(repo, httpserver):
    repo.service(auth=AUTH)
    repo.key()
    repo.probe()
    repo.fact()
    httpserver.expect_request("/v1/items").respond_with_json(
        {"error": {"code": 400, "message": "Unable to parse range"}}, status=400)
    report = tick(repo, httpserver)
    assert outcomes(report) == {"items-list": "fail"}
    assert report.refused == []
    assert repo.results()[0]["facts"][0]["change"] == "failed"


def test_refusal_text_on_a_keyless_step_is_the_api_answer(repo, httpserver):
    # `auth: none` sends no key of ours: what it gets is the API's behaviour (the invalid-key
    # probes assert exactly such texts).
    repo.service(auth=AUTH)
    repo.key()
    repo.probe(steps=[{"do": "http", "method": "GET", "path": "/v1/items", "auth": "none"}],
               **{"assert": [{"step": 1, "status": 400}]})
    repo.fact()
    _geo(httpserver)
    report = tick(repo, httpserver)
    assert outcomes(report) == {"items-list": "pass"}
    assert report.refused == []


def test_rejected_key_text_on_an_invalid_key_step_is_the_api_answer(repo, httpserver):
    # `auth: invalid` sends the runner's fake constant, not our key: an invalid-key answer there
    # is exactly what the probe measures.
    repo.service(auth=AUTH)
    repo.key()
    repo.probe(steps=[{"do": "http", "method": "GET", "path": "/v1/items", "auth": "invalid"}],
               **{"assert": [{"step": 1, "status": 401}]})
    repo.fact()
    httpserver.expect_request("/v1/items").respond_with_json({"error": "Invalid key"}, status=401)
    report = tick(repo, httpserver)
    assert outcomes(report) == {"items-list": "pass"}
    assert report.refused == []


def test_refusals_need_a_key():
    with pytest.raises(ValidationError, match="refusals need key_name"):
        Service.model_validate(service_doc(auth={"kind": "bearer", "refusals": REFUSALS}))


def test_gemini_declares_the_location_refusal():
    service = Service.model_validate(plain(load_yaml(ROOT / "services/google-gemini.yaml")))
    reasons = {(r.status, r.message): r.reason for r in service.auth.refusals}
    assert reasons[(400, GEO)] == "vantage_blocked"
    assert reasons[(400, "API key not valid. Please pass a valid API key.")] == "key_rejected"


BLOCKED = {**AUTH, "blocked_vantages": ["illouminus"]}


def test_blocked_vantage_skips_keyed_probes_without_a_request(repo, httpserver):
    # Since 2026-12-16 the Gemini probes are not sent from illouminus: every tick there was
    # `refused` and the probe unit stood failed every 15 minutes.
    repo.service(auth=BLOCKED)
    repo.key()
    repo.probe()
    path = repo.fact()
    before = path.read_bytes()
    report = tick(repo, httpserver)
    assert outcomes(report) == {"items-list": "skipped:vantage_blocked"}
    assert report.refused == [] and report.ok
    assert httpserver.log == []
    assert path.read_bytes() == before
    line = repo.results()[-1]
    assert line["outcome"] == "skipped:vantage_blocked" and line["vantage"] == "illouminus"
    assert "auth.blocked_vantages" in line["detail"]


def test_blocked_vantage_still_runs_keyless_probes_and_other_vantages(repo, httpserver):
    repo.service(auth=BLOCKED)
    repo.key()
    repo.probe(steps=[{"do": "http", "method": "GET", "path": "/v1/items", "auth": "none"}],
               **{"assert": [{"step": 1, "status": 400}]})
    repo.fact()
    _geo(httpserver)
    assert outcomes(tick(repo, httpserver)) == {"items-list": "pass"}


def test_other_vantage_sends_the_keyed_probe(repo, httpserver):
    repo.service(auth=BLOCKED)
    repo.key()
    repo.probe()
    repo.fact()
    httpserver.expect_request("/v1/items").respond_with_json({"items": []})
    report = tick(repo, httpserver, vantage="freebox")
    assert "skipped:vantage_blocked" not in outcomes(report).values()
    assert len(httpserver.log) == 1


def test_blocked_vantages_need_the_vantage_refusal():
    auth = {**AUTH, "refusals": [REFUSALS[1]], "blocked_vantages": ["illouminus"]}
    with pytest.raises(ValidationError, match="blocked_vantages need a vantage_blocked refusal"):
        Service.model_validate(service_doc(auth=auth))


def test_gemini_keyed_probes_are_off_illouminus():
    service = Service.model_validate(plain(load_yaml(ROOT / "services/google-gemini.yaml")))
    assert service.auth.blocked_vantages == ("illouminus",)


def test_blocked_vantages_are_unique():
    auth = {**AUTH, "blocked_vantages": ["illouminus", "illouminus"]}
    with pytest.raises(ValidationError, match="must be unique"):
        Service.model_validate(service_doc(auth=auth))


@pytest.mark.parametrize(("refusals", "valid"), [
    (REFUSALS, True),
    ([REFUSALS[1]], False),
])
def test_json_schema_ties_blocked_vantages_to_the_vantage_refusal(refusals, valid):
    doc = service_doc(auth={**AUTH, "refusals": refusals, "blocked_vantages": ["illouminus"]})
    errors = list(validator_for("service").iter_errors(doc))
    assert (errors == []) is valid, [e.message for e in errors]


def test_blocked_vantage_dry_run_and_summary(repo, httpserver):
    repo.service(auth=BLOCKED)
    repo.key()
    repo.probe()
    repo.fact()
    report = tick(repo, httpserver, dry_run=True)
    assert outcomes(report) == {"items-list": "skipped:vantage_blocked"}
    assert _summary(report).startswith(
        "dry run: 0 would run, 0 skipped:no_key, 1 skipped:vantage_blocked, 0 not due")
    report = tick(repo, httpserver)
    assert "1 skipped:vantage_blocked, 0 not due" in _summary(report)


def test_summary_omits_blocked_when_there_is_none(repo, httpserver):
    repo.service(auth=AUTH)
    repo.key()
    repo.probe()
    repo.fact()
    httpserver.expect_request("/v1/items").respond_with_json({"items": []})
    assert "vantage_blocked" not in _summary(tick(repo, httpserver))
