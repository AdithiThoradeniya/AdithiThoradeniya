"""The small dot figure that stands beside the contact details and points at them.

The grid in figure.txt is the dot art this repo already published, downsampled two to one.
It is drawn small and in a single mid tone, so it reads as a silhouette on either page
colour and stays well out of the way of everything above it.
"""
from __future__ import annotations

from pathlib import Path
from typing import List, Tuple

from .svg import document, num

GRID = Path(__file__).with_name("figure.txt")
ASPECT = 3 / 4      # one grid cell is 4 units wide for every 3 units tall
DOT = 0.92          # dot diameter as a fraction of the cell width


def load_grid(path: Path = GRID) -> List[str]:
    lines = [ln.rstrip("\n") for ln in path.read_text(encoding="utf-8").splitlines()]
    return [ln for ln in lines if ln and not ln.startswith("#")]


def _cells(rows: List[str]) -> Tuple[int, int]:
    return max(len(r) for r in rows), len(rows)


def render_figure(width: int, colour: str, rows: List[str] = None) -> str:
    """The figure `width` px across, drawn in `colour`."""
    rows = load_grid() if rows is None else rows
    cols, lines = _cells(rows)
    step = width / cols
    drop = step * ASPECT
    dots = "".join(
        f"M{num(x * step)} {num(y * drop)}h0"
        for y, row in enumerate(rows)
        for x, cell in enumerate(row)
        if cell == "#"
    )
    height = lines * drop
    pad = step
    body = (f'<path d="{dots}" stroke="{colour}" stroke-width="{num(step * DOT)}" '
            f'stroke-linecap="round" fill="none"/>')
    # Half a cell of breathing room on every side, so round dot caps are not clipped.
    box = f"{num(-pad / 2)} {num(-pad / 2)} {num(width + pad)} {num(height + pad)}"
    return document(round(width + pad), round(height + pad), body,
                    decorative=True, view_box=box)
