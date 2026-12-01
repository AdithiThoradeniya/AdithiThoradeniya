"""The stack, laid out on three concentric walls drawn as full circles.

Inner tier first. The walls themselves are transparent: circles, logos and names, with
nothing painted behind them. They are centred on a board the same width as every other
panel in the README, so the section lines up with the ones above and below it.
Tools are spread evenly round each circle, starting at the top.
"""
from __future__ import annotations

import math
from typing import Dict, List

from .icons import Icon, draw_logo
from .svg import document, num, text

WIDTH = 860
CX = WIDTH / 2
TOP_PAD = 26
FIRST_R = 118
RING_GAP = 96
LOGO = 30
INSET = 31         # how far inside its wall a logo sits, centre to line
NAME_DROP = 21     # from the logo's centre down to the name
NAME = 9
START = 90.0       # the first tool sits at the top of each circle
LEGEND_GAP = 44


def _centre_y(tiers: int) -> float:
    return TOP_PAD + FIRST_R + max(tiers - 1, 0) * RING_GAP


def render_stack(tiers: List[Dict], icons: Dict[str, Icon], theme) -> str:
    """tiers are ordered inner first; each = {name, tools: [{name, icon|mono}]}."""
    cy = _centre_y(len(tiers))
    outer = FIRST_R + max(len(tiers) - 1, 0) * RING_GAP
    height = round(cy + outer + LEGEND_GAP + 18)
    # A soft board behind the whole thing, so the walls sit on something and the two
    # near black logos stay readable when GitHub is in dark mode.
    parts: List[str] = [
        f'<rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{height - 1}" rx="18" '
        f'fill="{theme.board}" stroke="{theme.board_edge}"/>'
    ]

    for index, tier in enumerate(tiers):
        colour = theme.rings[index % len(theme.rings)]
        r = FIRST_R + index * RING_GAP
        parts.append(f'<circle cx="{num(CX)}" cy="{num(cy)}" r="{num(r)}" fill="none" '
                     f'stroke="{colour}" stroke-opacity="0.8" stroke-width="1.8"/>')

        tools = tier["tools"]
        for i, tool in enumerate(tools):
            a = math.radians(START - 360.0 * i / len(tools))
            cos_a, sin_a = math.cos(a), math.sin(a)
            lr = r - INSET
            x, y = CX + lr * cos_a, cy - lr * sin_a
            parts.append(draw_logo(icons.get(tool.get("icon", "")),
                                   tool.get("mono", tool["name"][:2]), x, y, LOGO, theme.muted))

            # Each name sits centred just under its logo. Stepping names inward let long
            # ones at the sides run across the next wall in; under the logo they stay in
            # their own band all the way round.
            nx, ny, anchor = x, y + NAME_DROP + 3, "middle"
            parts.append(text(nx, ny, tool["name"], size=NAME, fill=theme.muted,
                              anchor=anchor, weight="600"))

    # Legend, so each wall is named once in plain words.
    bottom = cy + outer + LEGEND_GAP
    gap = 196
    start = CX - gap * (len(tiers) - 1) / 2
    for index, tier in enumerate(tiers):
        colour = theme.rings[index % len(theme.rings)]
        x = start + index * gap
        parts.append(f'<circle cx="{num(x - 74)}" cy="{num(bottom - 4)}" r="4" fill="{colour}"/>')
        parts.append(text(x - 62, bottom, tier["name"].upper(), size=10, fill=theme.muted,
                          weight="700", spacing=1.6))

    alt = "Stack: " + "; ".join(
        f"{t['name']}: " + ", ".join(tool["name"] for tool in t["tools"]) for t in tiers)
    return document(WIDTH, height, "".join(parts), title=alt)
