# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Put the manual page into the wheel, so that installing the tool installs it."""

from __future__ import annotations

import runpy
from pathlib import Path
from typing import Any

from hatchling.builders.hooks.plugin.interface import BuildHookInterface


class ManualPage(BuildHookInterface):
    """Build ``agtmls-scorecard.1`` and install it under ``share/man/man1``."""

    def initialize(self, version: str, build_data: dict[str, Any]) -> None:
        script = runpy.run_path(str(Path(self.root) / "scripts" / "build_manpage.py"))
        page = script["build"]()
        build_data["shared_data"][str(page)] = f"share/man/man1/{page.name}"
