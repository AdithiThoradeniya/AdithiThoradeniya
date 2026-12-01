"""Generate every README SVG from profile.yml.

Usage: python scripts/build.py [repo_root]
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import List

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))

from profile_assets.braille import dot_grid, fingertip  # noqa: E402
from profile_assets.breach import render_breach  # noqa: E402
from profile_assets.expeditions import render_header, render_row  # noqa: E402
from profile_assets.hero import render_hero  # noqa: E402
from profile_assets.icons import load_icon_paths  # noqa: E402
from profile_assets.theme import SURVEY_CORPS as THEME  # noqa: E402
from profile_assets.tickets import render_ticket  # noqa: E402
from profile_assets.walls import render_walls  # noqa: E402


def build(root: Path) -> List[Path]:
    profile = yaml.safe_load((root / "profile.yml").read_text(encoding="utf-8"))
    hero = profile["hero"]
    photo = root / hero["portrait"]
    if not photo.exists():
        raise SystemExit(f"missing {hero['portrait']}: cut Eren out of the still first (see profile.yml)")

    icons = load_icon_paths(root / "assets" / "icons")
    out_dir = root / "assets"
    written: List[Path] = []

    def write(name: str, svg: str) -> None:
        path = out_dir / name
        path.write_text(svg, encoding="utf-8")
        written.append(path)

    # dots mark the dark areas: the card is cream
    grid = dot_grid(photo, hero["cols"], hero["rows"], invert=True, gamma=hero["gamma"],
                    outline=hero.get("outline", False))
    tip = fingertip(photo, hero["cols"], hero["rows"])
    write("hero.svg", render_hero(hero, grid, tip, icons, THEME))
    write("walls.svg", render_walls(profile["walls"], icons, THEME))
    write("breach.svg", render_breach(THEME))
    exp = profile["expeditions"]
    write("expeditions-header.svg", render_header(exp["title"], exp["subtitle"], THEME))
    for n, row in enumerate(exp["log"], start=1):
        write(f"expedition-{n}.svg", render_row(row, THEME))
    for ticket in profile["tickets"]:
        write(f"ticket-{ticket['id']}.svg", render_ticket(ticket, THEME))
    return written


if __name__ == "__main__":
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    for p in build(root):
        print(p.relative_to(root))
