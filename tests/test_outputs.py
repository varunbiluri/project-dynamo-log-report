import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def expected_summary():
    paths = Counter()
    ips = set()
    total = 0

    with LOG_PATH.open() as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            total += 1
            ips.add(line.split()[0])

            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1

    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def load_report():
    with REPORT_PATH.open() as f:
        return json.load(f)


def test_report_exists():
    """Success criterion 1: Produce /app/report.json."""
    assert REPORT_PATH.exists(), "report.json was not created"


def test_report_schema():
    """Success criterion 2: report.json contains the required JSON fields."""
    report = load_report()

    assert isinstance(report, dict)

    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }


def test_report_values():
    """Success criterion 3: report.json contains the correct summary values."""
    assert load_report() == expected_summary()