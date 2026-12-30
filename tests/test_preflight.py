import sys

import pytest

from scripts import preflight


@pytest.fixture(autouse=True)
def isolated(monkeypatch):
    monkeypatch.setenv("PLANFIX_TOKEN", "private-test-value")
    monkeypatch.setenv("PLANFIX_BASE_URL", "https://example.planfix.ru/rest")
    monkeypatch.setenv("PLANFIX_PREFLIGHT_TASK_LIST", "1")
    monkeypatch.setattr(preflight, "PlanfixClient", lambda *_: pytest.fail("unexpected client"))
    monkeypatch.setattr(sys, "argv", ["planfix-mcp-preflight", "--offline"])


def check(capsys, expected):
    with pytest.raises(SystemExit) as result:
        preflight.main()
    assert result.value.code == expected
    out = capsys.readouterr().out
    assert "private-test-value" not in out
    return out


@pytest.mark.parametrize("domain", ["ru", "com"])
def test_offline(monkeypatch, capsys, domain):
    monkeypatch.setenv("PLANFIX_BASE_URL", f"https://example.planfix.{domain}/rest/")
    assert "access unverified" in check(capsys, 0)


@pytest.mark.parametrize("url", [
    "https://example.planfix.ru", "http://example.planfix.com/rest",
    "https://private-test-value@example.com/rest", "https://example.com/rest?private-test-value",
    "https://example.com:bad/rest", "https://[bad/rest", "https:///rest",
])
def test_invalid_url(monkeypatch, capsys, url):
    monkeypatch.setenv("PLANFIX_BASE_URL", url)
    assert "PLANFIX_BASE_URL" in check(capsys, 2)


def test_missing_token(monkeypatch, capsys):
    def unavailable():
        raise RuntimeError("private-test-value")

    monkeypatch.delenv("PLANFIX_TOKEN")
    monkeypatch.setattr("planfix_mcp.config.load_secrets", unavailable)
    assert "PLANFIX_TOKEN" in check(capsys, 2)


def test_invalid_setting(monkeypatch, capsys):
    monkeypatch.setenv("PLANFIX_RETRY_MAX", "private-test-value")
    assert "PLANFIX_RETRY_MAX" in check(capsys, 2)


def test_default_still_runs_live_preflight(monkeypatch, capsys):
    async def fake_live():
        return 7

    monkeypatch.setattr(sys, "argv", ["planfix-mcp-preflight"])
    monkeypatch.setattr(preflight, "_run_preflight", fake_live)
    check(capsys, 7)
