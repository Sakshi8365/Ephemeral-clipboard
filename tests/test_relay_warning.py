import pytest

from eclip.client import warn_if_insecure_relay


def test_warns_for_remote_ws_relay(capsys: pytest.CaptureFixture[str]) -> None:
    warn_if_insecure_relay("ws://example.com:8765")
    captured = capsys.readouterr()
    assert "wss://" in captured.err
    assert captured.out == ""


def test_no_warning_for_loopback_ws_relay(capsys: pytest.CaptureFixture[str]) -> None:
    for url in ("ws://127.0.0.1:8765", "ws://localhost:8765", "ws://[::1]:8765"):
        warn_if_insecure_relay(url)
    captured = capsys.readouterr()
    assert captured.err == ""


def test_no_warning_for_wss_relay(capsys: pytest.CaptureFixture[str]) -> None:
    warn_if_insecure_relay("wss://example.com:8765")
    captured = capsys.readouterr()
    assert captured.err == ""