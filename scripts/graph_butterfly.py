"""Turn the contribution-graph snake into a butterfly.

Platane/snk exposes colours only, not shapes, so this rewrites its output. The snake is
four rounded rects, `class="s s0"` (head) through `"s s3"` (tail), each driven by its own
`@keyframes sN` that does nothing but translate between cells. Swapping each rect for a
group of the same class inherits that movement untouched, so the butterfly flies the exact
path the solver found: head becomes the butterfly, the three trailing segments become a
fading trail of motes.

The wings flap on their own short animation, independent of the path animation.

Usage: python scripts/graph_butterfly.py dist/snake.svg [more.svg ...]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import List

sys.path.insert(0, str(Path(__file__).resolve().parent))

from profile_assets.motifs import FLAP_CSS, butterfly, mote  # noqa: E402

# snk's own CSS variable for the snake colour, set per output by `color_snake`.
WING_FILL = "var(--cs)"
TRAIL_FILL = "#455F5B"

CELL = 16.0           # grid pitch in snk's output
BUTTERFLY_SIZE = 14.0  # a shade smaller than the 14.4px head rect it replaces
TRAIL = ((3.0, 0.50), (2.2, 0.34), (1.5, 0.20))  # (radius, opacity) for s1, s2, s3

_SEGMENT = re.compile(r'<rect class="s s(\d+)"[^>]*?/>')
_STYLE_END = "</style>"


class NotSnkOutput(ValueError):
    """The file does not look like Platane/snk output."""


def _segment_body(index: int) -> str:
    """The shapes that replace segment `index`, centred in its cell."""
    if index == 0:
        return butterfly(BUTTERFLY_SIZE, WING_FILL)
    radius, opacity = TRAIL[min(index - 1, len(TRAIL) - 1)]
    return mote(radius, TRAIL_FILL, opacity)


def convert(svg: str) -> str:
    """Return `svg` with the snake replaced by a butterfly and its trail."""
    seen: List[int] = []

    def replace(match: re.Match) -> str:
        index = int(match.group(1))
        seen.append(index)
        half = CELL / 2
        return (
            f'<g class="s s{index}">'
            f'<g transform="translate({half:g} {half:g})">{_segment_body(index)}</g>'
            f"</g>"
        )

    out = _SEGMENT.sub(replace, svg)
    if not seen:
        raise NotSnkOutput("no '<rect class=\"s sN\">' segments found")
    if sorted(seen) != list(range(len(seen))):
        raise NotSnkOutput(f"unexpected segment indices: {sorted(seen)}")
    if _STYLE_END not in out:
        raise NotSnkOutput("no <style> block to extend")
    return out.replace(_STYLE_END, FLAP_CSS + _STYLE_END, 1)


def main(paths: List[str]) -> int:
    if not paths:
        print(__doc__, file=sys.stderr)
        return 2
    for name in paths:
        path = Path(name)
        original = path.read_text(encoding="utf-8")
        path.write_text(convert(original), encoding="utf-8")
        print(f"butterfly {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
