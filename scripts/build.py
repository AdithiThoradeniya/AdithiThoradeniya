"""Generate every README SVG from profile.yml.

Usage: python scripts/build.py [repo_root]
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import List

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))

from profile_assets.box import render_box  # noqa: E402
from profile_assets.cases import render_header, render_row  # noqa: E402
from profile_assets.hero import render_hero  # noqa: E402
from profile_assets.icons import load_icon_paths  # noqa: E402
from profile_assets.purify import render_purify  # noqa: E402
from profile_assets.theme import PARIS_NIGHT as THEME  # noqa: E402
from profile_assets.tickets import render_ticket  # noqa: E402


def build(root: Path) -> List[Path]:
    profile = yaml.safe_load((root / "profile.yml").read_text(encoding="utf-8"))
    icons = load_icon_paths(root / "assets" / "icons")
    out_dir = root / "assets"
    written: List[Path] = []

    def write(name: str, svg: str) -> None:
        path = out_dir / name
        path.write_text(svg, encoding="utf-8")
        written.append(path)

    write("hero.svg", render_hero(profile["hero"], icons, THEME))
    write("box.svg", render_box(profile["box"], icons, THEME))
    write("purify.svg", render_purify(THEME))
    cases = profile["cases"]
    write("cases-header.svg", render_header(cases["title"], cases["subtitle"], THEME))
    for n, case in enumerate(cases["log"], start=1):
        write(f"case-{n}.svg", render_row(case, THEME))
    for ticket in profile["tickets"]:
        write(f"ticket-{ticket['id']}.svg", render_ticket(ticket, THEME))
    return written


if __name__ == "__main__":
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    for p in build(root):
        print(p.relative_to(root))
