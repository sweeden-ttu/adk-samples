#!/usr/bin/env python3
# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Append Consumer Law milestone blurb to each sample README if not present."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gen_studio_milestones import AGENT_TO_MILESTONE  # noqa: E402

MARKER = "<!-- studio-milestone -->"
BLURB = """
{marker}

## Consumer Law Application milestone

This sample is mapped to a **studio milestone** for the
[Consumer Law Application](https://github.com/users/sweeden-ttu/projects/11) project.
See **[`STUDIO_MILESTONE.md`](STUDIO_MILESTONE.md)** in this folder for the milestone ID,
objectives, and demo prompts.
"""


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    for folder, mid in sorted(AGENT_TO_MILESTONE.items()):
        readme = root / folder / "README.md"
        if not readme.is_file():
            print(f"skip no README: {folder}")
            continue
        text = readme.read_text(encoding="utf-8")
        if MARKER in text:
            print(f"skip already: {folder}")
            continue
        readme.write_text(
            text.rstrip() + BLURB.format(marker=MARKER) + "\n",
            encoding="utf-8",
        )
        print(f"updated {folder}/README.md ({mid})")
    print("done")


if __name__ == "__main__":
    main()
