import json
import re
from collections import Counter
from pathlib import Path

LOG_PATH = Path("/app/access.log")
REPORT_PATH = Path("/app/report.json")
REQUEST_RE = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ')


def _expected():
    # re-derive the correct answer from the raw log so we're not just
    # trusting the agent's own math
    total = 0
    ips = set()
    paths = Counter()
    for line in LOG_PATH.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = REQUEST_RE.search(line)
        if m:
            paths[m.group(1)] += 1
    top_path = paths.most_common(1)[0][0] if paths else None
    return {"total_requests": total, "unique_ips": len(ips), "top_path": top_path}


def test_report_exists():
    # criterion 1 - report has to exist
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_nonempty():
    # criterion 1 - and not be empty
    assert Path("/app/report.json").stat().st_size > 0, "report.json is empty"


def test_total_requests_correct():
    """criterion 2: total_requests has to match the real count from access.log"""
    data = json.loads(REPORT_PATH.read_text())
    expected = _expected()
    assert data.get("total_requests") == expected["total_requests"], (
        f"total_requests: expected {expected['total_requests']}, got {data.get('total_requests')}"
    )


def test_unique_ips_correct():
    # criterion 3 - unique ip count
    data = json.loads(REPORT_PATH.read_text())
    expected = _expected()
    assert data.get("unique_ips") == expected["unique_ips"], (
        f"unique_ips: expected {expected['unique_ips']}, got {data.get('unique_ips')}"
    )


def test_top_path_correct():
    """criterion 4 - top_path must be the actual most-requested path"""
    data = json.loads(REPORT_PATH.read_text())
    expected = _expected()
    assert data.get("top_path") == expected["top_path"], (
        f"top_path: expected {expected['top_path']}, got {data.get('top_path')}"
    )