"""Skills as an original hexagonal jewel box seen from above: three tiers of slots."""
from __future__ import annotations

import math
from typing import Dict, List, Tuple

from .icons import Icon, draw_player
from .svg import document, esc, num, text, text_width

WIDTH = 860
CX = WIDTH / 2
BOUNDS = (105.0, 190.0, 275.0)   # outer edge radius of each tier, inner first
SQ3 = math.sqrt(3) / 2
CY = 34 + BOUNDS[-1] * SQ3
HEIGHT = int(CY + BOUNDS[-1] * SQ3 + 40)
ICON = 26
TOP_GAP = 116                    # perimeter left empty at top centre for the tier plaque


def _vertices(r: float) -> List[Tuple[float, float]]:
    """Flat-top hexagon, clockwise from the top-centre point back to it."""
    pts = [(CX, CY - r * SQ3)]
    for deg in (300, 0, 60, 120, 180, 240):
        a = math.radians(deg)
        pts.append((CX + r * math.cos(a), CY + r * math.sin(a)))
    pts.append(pts[0])
    return pts


def _polygon(r: float) -> str:
    return " ".join(f"{num(x)},{num(y)}" for x, y in _vertices(r)[1:-1])


def _along(r: float, dist: float) -> Tuple[float, float]:
    """Point dist px clockwise along the hexagon of radius r from its top centre."""
    pts = _vertices(r)
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        seg = math.hypot(x2 - x1, y2 - y1)
        if dist <= seg:
            t = dist / seg
            return x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
        dist -= seg
    return pts[-1]


def render_box(tiers: List[Dict], icons: Dict[str, Icon], theme) -> str:
    """tiers are ordered inner first; each = {name, tools: [{name, icon|mono}]}."""
    parts: List[str] = [
        f'<rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="14" fill="{theme.bg}" '
        f'stroke="{theme.accent}" stroke-opacity=".7"/>',
        # the box itself: a red double rim, tiers alternating navy shades
        f'<polygon points="{_polygon(BOUNDS[-1] + 8)}" fill="none" stroke="{theme.accent}" stroke-width="2"/>',
    ]
    for i in reversed(range(len(BOUNDS))):
        fill = theme.surface if i % 2 == 0 else theme.bg
        stroke = (f'stroke="{theme.accent}" stroke-width="2.5"' if i == len(BOUNDS) - 1 else
                  f'stroke="{theme.muted}" stroke-opacity=".7" stroke-dasharray="1 5" stroke-width="2" '
                  f'stroke-linecap="round"')
        parts.append(f'<polygon points="{_polygon(BOUNDS[i])}" fill="{fill}" {stroke}/>')
    parts.append(f'<rect x="{num(CX - 16)}" y="{num(CY + (BOUNDS[-1] + 8) * SQ3 - 6)}" width="32" height="12" '
                 f'rx="3" fill="{theme.gold}"/>')   # the clasp

    labels: List[str] = []
    for tier, (inner, outer) in zip(tiers, zip((0.0,) + BOUNDS[:-1], BOUNDS)):
        mid = (inner + outer) / 2 if inner else outer * 0.6
        tools = tier["tools"]
        perimeter = 6 * mid
        gap = TOP_GAP if inner else 0
        step = (perimeter - gap) / len(tools)
        for i, tool in enumerate(tools):
            x, y = _along(mid, gap / 2 + (i + 0.5) * step)
            parts.append(draw_player(icons.get(tool.get("icon", "")), tool.get("mono", tool["name"][:2]),
                                     x, y - 6, ICON, theme))
            parts.append(text(x, y + ICON / 2 + 6, tool["name"], size=9, fill=theme.text, anchor="middle"))
        # plaque on the tier's top edge
        label = tier["name"].upper()
        w = text_width(label, 10) + len(label) * 2 + 24
        py = CY - outer * SQ3
        labels.append(f'<rect x="{num(CX - w / 2)}" y="{num(py - 10)}" width="{num(w)}" height="20" rx="10" '
                      f'fill="{theme.bg}" stroke="{theme.accent}" stroke-width="1.5"/>'
                      f'<text x="{num(CX)}" y="{num(py + 4)}" font-size="10" font-weight="700" letter-spacing="2" '
                      f'text-anchor="middle" fill="{theme.ink}">{esc(label)}</text>')
    parts.extend(labels)

    count = sum(len(t["tools"]) for t in tiers)
    parts.append(text(CX, CY + 4, f"{count} TOOLS", size=11, fill=theme.accent, weight="800", anchor="middle",
                      spacing=3))
    alt = "The Miracle Box: " + "; ".join(
        f"{t['name']}: " + ", ".join(x["name"] for x in t["tools"]) for t in tiers)
    return document(WIDTH, HEIGHT, "".join(parts), title=alt)
