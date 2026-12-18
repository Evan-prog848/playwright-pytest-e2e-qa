"""Turn a JUnit XML report into a Markdown table for the GitHub job summary.

Usage: python scripts/junit_summary.py artifacts/junit-chromium.xml "Chromium"
"""

import os
import sys
import xml.etree.ElementTree as ET


def main(path: str, label: str) -> None:
    root = ET.parse(path).getroot()
    suites = [root] if root.tag == "testsuite" else list(root.iter("testsuite"))
    totals = {"tests": 0, "failures": 0, "errors": 0, "skipped": 0}
    for suite in suites:
        for key in totals:
            totals[key] += int(suite.get(key, 0))
    passed = totals["tests"] - totals["failures"] - totals["errors"]
    passed -= totals["skipped"]

    lines = [
        f"### {label}",
        "",
        "| Passed | Expected failures (known defects) | Failed | Errors |",
        "|---:|---:|---:|---:|",
        f"| {passed} | {totals['skipped']} | {totals['failures']} | "
        f"{totals['errors']} |",
        "",
    ]
    text = "\n".join(lines)
    summary_file = os.getenv("GITHUB_STEP_SUMMARY")
    if summary_file:
        with open(summary_file, "a", encoding="utf-8") as handle:
            handle.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
