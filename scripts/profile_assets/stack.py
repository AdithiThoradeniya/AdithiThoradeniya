"""The stack as a plain grid of logo tiles: no rings, no names, nothing to read past.

Tools run in profile order, wrapping into rows that are centred on a board as wide as
every other panel. There is a light and a dark version. A handful of logos are drawn in
near black, which would vanish on a dark tile, so the dark version repaints exactly those
colours in the theme's tile ink and leaves every other brand colour alone.
"""
from __future__ import annotations

import re
from typing import Dict, List

from .icons import Icon, draw_logo
from .svg import document, num

WIDTH = 860
TILE = 56
GAP = 10
RADIUS = 12
LOGO = 32
PAD_Y = 2          # room for the tile outline at the top and bottom edges

# Fills that read as black. Vercel's mark has no fill at all, so it takes the wrapper's.
_NEAR_BLACK = re.compile(r'(fill|stop-color)="#(?:181616|161414|000|000000)"', re.I)
# Two brand blues that sink into a dark tile, each swapped for a lighter blue of its own hue.
_DIM = {"#00618a": "#4FA3CF", "#0074bd": "#4A9FE3"}


def per_row(width: int = WIDTH) -> int:
    return max(1, (width + GAP) // (TILE + GAP))


def _ink(icon: Icon, ink: str, lift: bool) -> Icon:
    body = _NEAR_BLACK.sub(lambda m: f'{m.group(1)}="{ink}"', icon.body)
    if lift:
        for dim, light in _DIM.items():
            body = re.sub(dim, light, body, flags=re.I)
    return icon._replace(body=body)


def render_stack(tiers: List[Dict], icons: Dict[str, Icon], theme) -> str:
    """tiers = [{name, tools: [{name, icon|mono}]}]; the tiers only set the order."""
    tools = [tool for tier in tiers for tool in tier["tools"]]
    cols = per_row()
    rows = max(1, -(-len(tools) // cols))
    height = PAD_Y * 2 + rows * TILE + (rows - 1) * GAP
    t = theme.tile

    parts: List[str] = []
    for r in range(rows):
        row = tools[r * cols:(r + 1) * cols]
        span = len(row) * TILE + (len(row) - 1) * GAP
        x0 = (WIDTH - span) / 2
        y = PAD_Y + r * (TILE + GAP)
        for i, tool in enumerate(row):
            x = x0 + i * (TILE + GAP)
            parts.append(f'<rect x="{num(x + 0.5)}" y="{num(y + 0.5)}" width="{TILE - 1}" '
                         f'height="{TILE - 1}" rx="{RADIUS}" fill="{t.fill}" stroke="{t.edge}"/>')
            icon = icons.get(tool.get("icon", ""))
            if icon:
                icon = _ink(icon, t.ink, t.lift)
            logo = draw_logo(icon, tool.get("mono", tool["name"][:2]),
                             x + TILE / 2, y + TILE / 2, LOGO, t.ink)
            parts.append(f'<g fill="{t.ink}">{logo}</g>')

    alt = "Tech stack: " + ", ".join(tool["name"] for tool in tools)
    return document(WIDTH, height, "".join(parts), title=alt)
