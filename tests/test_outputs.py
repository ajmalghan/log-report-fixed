import json
import re
from collections import Counter
from pathlib import Path

LOG_PATH = Path("/app/access.log")
REPORT_PATH = Path("/app/report.json")


def _true_stats():
    """Work out the real numbers straight from the log file, instead of
    hardcoding them, so this still works if someone swaps the log later."""
    paths, ips, total = Counter(), set(), 0
    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    top_count = max(paths.values())
    top_paths = {p for p, c in paths.items() if c == top_count}
    return total, len(ips), top_paths


def test_report_exists_and_valid_json():
    """Criterion 1 — the report file needs to exist and actually be JSON,
    not just some file sitting at that path."""
    assert REPORT_PATH.exists(), "no report.json found"
    json.loads(REPORT_PATH.read_text())  # blows up here if it's not real JSON


def test_total_requests():
    """Criterion 2 — total_requests has to match the real request count,
    not just be some number."""
    true_total, _, _ = _true_stats()
    report = json.loads(REPORT_PATH.read_text())
    assert report.get("total_requests") == true_total


def test_unique_ips():
    """Criterion 3 — unique_ips has to match how many distinct IPs
    actually show up in the log."""
    _, true_unique_ips, _ = _true_stats()
    report = json.loads(REPORT_PATH.read_text())
    assert report.get("unique_ips") == true_unique_ips


def test_top_path():
    """Criterion 4 — top_path has to be the actual busiest page.
    If there's a tie for first place, any of the tied paths counts."""
    _, _, true_top_paths = _true_stats()
    report = json.loads(REPORT_PATH.read_text())
    assert report.get("top_path") in true_top_paths
