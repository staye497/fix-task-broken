import json
from pathlib import Path

import pytest

REPORT = Path("/app/report.json")


@pytest.fixture(scope="module")
def report():
    """Load /app/report.json once for the value assertions."""
    assert REPORT.exists(), "no /app/report.json found"
    return json.loads(REPORT.read_text())


def test_report_is_json_object():
    """Criterion 1: /app/report.json exists and contains a single JSON object."""
    assert REPORT.exists(), "no /app/report.json found"
    try:
        data = json.loads(REPORT.read_text())
    except json.JSONDecodeError as e:
        pytest.fail(f"/app/report.json is not valid JSON: {e}")
    assert isinstance(data, dict), f"report must be a JSON object, got {type(data).__name__}"


def test_report_keys_are_exact(report):
    """Criterion 2: exactly the keys total_requests, unique_ips, top_path — no others."""
    assert set(report) == {"total_requests", "unique_ips", "top_path"}, (
        f"expected exactly total_requests, unique_ips, top_path; got {sorted(report)}"
    )


def test_total_requests(report):
    """Criterion 3: total_requests is the integer count of non-empty log lines (6)."""
    value = report["total_requests"]
    assert isinstance(value, int) and not isinstance(value, bool), (
        f"total_requests must be an integer, got {type(value).__name__}"
    )
    assert value == 6, f"expected total_requests == 6, got {value}"


def test_unique_ips(report):
    """Criterion 4: unique_ips is the integer count of distinct client IPs (3)."""
    value = report["unique_ips"]
    assert isinstance(value, int) and not isinstance(value, bool), (
        f"unique_ips must be an integer, got {type(value).__name__}"
    )
    assert value == 3, f"expected unique_ips == 3, got {value}"


def test_top_path(report):
    """Criterion 5: top_path is the string path requested most often (/index.html)."""
    value = report["top_path"]
    assert isinstance(value, str), f"top_path must be a string, got {type(value).__name__}"
    assert value == "/index.html", f"expected top_path == '/index.html', got {value!r}"
