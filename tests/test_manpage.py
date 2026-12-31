# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""The command line answers for itself, and the manual page says the same.

The page is built from the parser, by ``scripts/build_manpage.py``. That needs
argparse-manpage, so the two comparisons run where it is installed: in the
"manual page" job of CI, which fails if they were skipped.
"""

from __future__ import annotations

import importlib.util
import os
import re
import runpy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROG = "agtmls-scorecard"
SECTIONS = [
    "NAME",
    "SYNOPSIS",
    "DESCRIPTION",
    "OPTIONS",
    "ARGUMENTS",
    "EXIT STATUS",
    "EXAMPLES",
    "REPORTING BUGS",
    "SEE ALSO",
]


def run(*args: str) -> subprocess.CompletedProcess[str]:
    env = {**os.environ, "PYTHONPATH": str(ROOT / "src")}
    return subprocess.run(
        [sys.executable, "-m", "agtmls_scorecard", *args],
        check=False,
        capture_output=True,
        text=True,
        env=env,
        timeout=60,
    )


def offered(usage: str) -> set[str]:
    """The options that ``--help`` lists."""
    entries = re.findall(r"^  (-\S+(?:,? \S+)*)", usage, re.MULTILINE)
    return set(re.findall(r"(?<= )--?[a-z][a-z-]*", " " + " ".join(entries)))


def documented(page: str) -> set[str]:
    """The options that have an entry of their own in the page."""
    entries = re.findall(r"^\.TP\n(\\fB\\-.*)$", page, re.MULTILINE)
    plain = re.sub(r"\\f[BIR]", " ", " ".join(entries)).replace("\\", "")
    return set(re.findall(r"(?<= )--?[a-z][a-z-]*", plain))


class CommandLine(unittest.TestCase):
    def test_version_and_help_print_to_stdout_and_end_well(self) -> None:
        sys.path.insert(0, str(ROOT / "src"))
        from agtmls_scorecard import __version__

        done = run("--version")
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        self.assertEqual(done.stdout, f"{PROG} {__version__}\n")
        done = run("--help")
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        self.assertIn("--fail-under", done.stdout)


@unittest.skipUnless(
    importlib.util.find_spec("argparse_manpage"), "needs argparse-manpage"
)
class ManualPage(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        script = runpy.run_path(str(ROOT / "scripts" / "build_manpage.py"))
        cls.version = script["release"]()[0]
        with tempfile.TemporaryDirectory() as folder:
            cls.page = script["build"](Path(folder) / "page.1").read_text(
                encoding="utf-8"
            )

    def test_the_page_and_the_help_have_the_same_options(self) -> None:
        options = offered(run("--help").stdout)
        self.assertLessEqual({"-h", "--help", "--version", "--json", "-v"}, options)
        self.assertEqual(documented(self.page), options)

    def test_the_page_has_every_section_in_order(self) -> None:
        found = re.findall(r"^\.SH (.+)$", self.page, re.MULTILINE)
        self.assertEqual([name for name in found if name in SECTIONS], SECTIONS)

    def test_the_page_names_the_version_that_the_program_prints(self) -> None:
        title = self.page.splitlines()[0].replace("\\", "")
        self.assertIn(f'"{PROG} {self.version}"', title)
        self.assertEqual(run("--version").stdout, f"{PROG} {self.version}\n")


if __name__ == "__main__":
    unittest.main()
