"""Run the assignment checks in order and save their complete console output."""

import os
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "static-analysis-report.md"
CHECKS = [
    ("1. Black", ["black", "--check", "--diff", "src"]),
    ("2. Flake8", ["flake8", "src", "--extend-ignore=CCR001"]),
    (
        "3. Cognitive complexity",
        ["flake8", "src", "--max-cognitive-complexity=7", "--select=CCR001"],
    ),
    ("4. Pyrefly", ["pyrefly", "check"]),
    ("5. Vulture", ["vulture", "src", "vulture_whitelist.py"]),
    ("6. Bandit", ["bandit", "-r", "src", "-q"]),
    ("7. Pytest", [sys.executable, "-m", "pytest", "-q"]),
]


def main():
    sections = ["# Static analysis and test results\n"]
    failures = []
    for title, command in CHECKS:
        executable = Path(sys.executable).parent / command[0]
        if executable.exists():
            command = [str(executable), *command[1:]]
        result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
        output = result.stdout + result.stderr
        status = "PASS" if result.returncode == 0 else "FAIL"
        print(f"{title}: {status} (exit {result.returncode})", flush=True)
        if output:
            print(output, flush=True)
        sections.extend(
            [
                f"## {title}: {status}\n",
                f"Command: `{ ' '.join(command) }`  \nExit code: `{result.returncode}`\n",
                f"```text\n{output.rstrip() or '(no output)'}\n```\n",
            ]
        )
        if result.returncode:
            failures.append(title)
    sections.insert(1, f"\nOverall: {'FAIL' if failures else 'PASS'}\n")
    report = "\n".join(sections)
    REPORT.write_text(report, encoding="utf-8")
    if summary := os.environ.get("GITHUB_STEP_SUMMARY"):
        Path(summary).write_text(report, encoding="utf-8")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
