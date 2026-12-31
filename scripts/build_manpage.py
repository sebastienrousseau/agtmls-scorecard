# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Build the manual page from the argument parser.

    python3 scripts/build_manpage.py      # writes build/man/agtmls-scorecard.1

The options come from ``agtmls_scorecard.cli.build_parser``, the rest from
``man/agtmls-scorecard.include``. ``hatch_build.py`` runs this for the wheel.
Needs argparse-manpage; the program itself needs nothing.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROG = "agtmls-scorecard"
PAGE = ROOT / "build" / "man" / f"{PROG}.1"


def release() -> tuple[str, str]:
    """The version, and the seconds of the day its changelog section names."""
    text = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    match = re.search(
        r"^## \[(\d+\.\d+\.\d+)\] - (\d{4}-\d\d-\d\d)$", text, re.MULTILINE
    )
    if match is None:
        raise SystemExit("CHANGELOG.md has no dated version")
    day = datetime.fromisoformat(match[2]).replace(tzinfo=timezone.utc)
    return match[1], str(int(day.timestamp()))


def build(page: Path = PAGE) -> Path:
    """Write the page. Its date is the release's, so every build is the same."""
    version, epoch = release()
    page.parent.mkdir(parents=True, exist_ok=True)
    paths = [str(ROOT / "src"), os.environ.get("PYTHONPATH", "")]
    command = [
        sys.executable,
        "-c",
        "from argparse_manpage.cli import main; main()",
        "--module",
        "agtmls_scorecard.cli",
        "--function",
        "build_parser",
        "--prog",
        PROG,
        "--project-name",
        PROG,
        "--version",
        version,
        "--description",
        "score a repository against the AgtMLS rubric",
        "--manual-title",
        f"{PROG} manual",
        "--author",
        "Sebastien Rousseau",
        "--url",
        f"https://github.com/sebastienrousseau/{PROG}",
        "--include",
        str(ROOT / "man" / f"{PROG}.include"),
        "--output",
        str(page),
    ]
    env = {
        **os.environ,
        "PYTHONPATH": os.pathsep.join(filter(None, paths)),
        "SOURCE_DATE_EPOCH": epoch,
        "COLUMNS": "80",
    }
    subprocess.run(command, check=True, env=env, cwd=ROOT)
    return page


if __name__ == "__main__":
    print(build())
