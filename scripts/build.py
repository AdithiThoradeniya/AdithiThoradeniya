"""Generate every README SVG from profile.yml.

Usage: python scripts/build.py [repo_root]
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import List

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))

from profile_assets.banner import render_banner  # noqa: E402
from profile_assets.contact import render_link  # noqa: E402
from profile_assets.figure import render_figure  # noqa: E402
from profile_assets.icons import load_icon_paths  # noqa: E402
from profile_assets.stack import render_stack  # noqa: E402
from profile_assets.theme import DARK, LIGHT  # noqa: E402
from profile_assets.work import render_row  # noqa: E402


def build(root: Path) -> List[Path]:
    profile = yaml.safe_load((root / "profile.yml").read_text(encoding="utf-8"))
    icons = load_icon_paths(root / "assets" / "icons")
    out_dir = root / "assets"
    out_dir.mkdir(parents=True, exist_ok=True)
    written: List[Path] = []

    def write(name: str, svg: str) -> None:
        path = out_dir / name
        path.write_text(svg, encoding="utf-8")
        written.append(path)

    write("banner.svg", render_banner(profile["banner"], LIGHT))
    write("stack.svg", render_stack(profile["stack"], icons, LIGHT))
    write("stack-dark.svg", render_stack(profile["stack"], icons, DARK))
    # The stack, project rows, contact links and figure get a dark version.
    for n, item in enumerate(profile["work"], start=1):
        write(f"work-{n}.svg", render_row(item, LIGHT))
        write(f"work-{n}-dark.svg", render_row(item, DARK))
    for item in profile["contact"]:
        write(f"contact-{item['id']}.svg", render_link(item, LIGHT))
        write(f"contact-{item['id']}-dark.svg", render_link(item, DARK))
    width = int(profile["figure"]["width"])
    write("figure.svg", render_figure(width, LIGHT.figure))
    write("figure-dark.svg", render_figure(width, DARK.figure))
    return written


if __name__ == "__main__":
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    for p in build(root):
        print(p.relative_to(root))
