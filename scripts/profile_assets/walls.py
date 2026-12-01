"""Skills as three concentric walls (Sina inside, Rose, Maria outside), logos along each wall."""
from __future__ import annotations

import math
from typing import Dict, List

from .icons import Icon, draw_player
from .svg import document, esc, num, text

WIDTH = 860
CX = WIDTH / 2
CY = 384              # centre of the semicircles, on the ground line
FIRST_R = 138         # radius of the inner wall
RING_GAP = 96         # radius step: room for a wall label plus the next wall's logo names
ARC_FROM, ARC_TO = 162.0, 18.0   # degrees; tools spread across this arc
ICON = 26
LABEL = 9


def _arc(r: float) -> str:
    return f"M{num(CX - r)} {num(CY)}A{num(r)} {num(r)} 0 0 1 {num(CX + r)} {num(CY)}"


def _merlons(r: float, theme) -> str:
    """Dotted crenellations: short radial ticks along the outside of a wall."""
    parts = []
    for deg in range(0, 181, 6):
        a = math.radians(deg)
        x1, y1 = CX + r * math.cos(a), CY - r * math.sin(a)
        x2, y2 = CX + (r + 5) * math.cos(a), CY - (r + 5) * math.sin(a)
        parts.append(f"M{num(x1)} {num(y1)}L{num(x2)} {num(y2)}")
    return (f'<path d="{"".join(parts)}" stroke="{theme.ink}" stroke-opacity=".45" stroke-width="2.4" '
            f'stroke-linecap="round" fill="none"/>')


def render_walls(walls: List[Dict], icons: Dict[str, Icon], theme) -> str:
    """walls are ordered inner first; each = {name, holds, tools: [{name, icon|mono}]}."""
    defs: List[str] = []
    parts: List[str] = []
    for ring, wall in enumerate(walls):
        r = FIRST_R + ring * RING_GAP
        parts.append(f'<path d="{_arc(r)}" fill="none" stroke="{theme.ink}" stroke-opacity=".55" '
                     f'stroke-width="2" stroke-dasharray="1 5" stroke-linecap="round"/>')
        parts.append(_merlons(r, theme))
        defs.append(f'<path id="wall{ring}" d="{_arc(r + 14)}"/>')
        label = f"{wall['name'].upper()} · {wall['holds'].upper()}"
        parts.append(
            f'<text font-size="10" font-weight="700" letter-spacing="2" fill="{theme.accent}">'
            f'<textPath href="#wall{ring}" startOffset="50%" text-anchor="middle">{esc(label)}</textPath></text>'
        )
        tools = wall["tools"]
        for i, tool in enumerate(tools):
            frac = 0.5 if len(tools) == 1 else i / (len(tools) - 1)
            a = math.radians(ARC_FROM + (ARC_TO - ARC_FROM) * frac)
            x, y = CX + (r - 34) * math.cos(a), CY - (r - 34) * math.sin(a)
            parts.append(draw_player(icons.get(tool.get("icon", "")), tool.get("mono", tool["name"][:2]),
                                     x, y, ICON, theme))
            parts.append(text(x, y + ICON / 2 + 11, tool["name"], size=LABEL, fill=theme.text, anchor="middle"))

    count = sum(len(w["tools"]) for w in walls)
    parts.append(f'<line x1="40" y1="{CY + 8}" x2="{WIDTH - 40}" y2="{CY + 8}" stroke="{theme.ink}" '
                 f'stroke-opacity=".5" stroke-dasharray="1 5" stroke-width="2" stroke-linecap="round"/>')
    parts.append(text(CX, CY + 34, f"PARADIS · {len(walls)} WALLS · {count} TOOLS", size=11, fill=theme.muted,
                      weight="700", anchor="middle", spacing=3))
    height = CY + 52
    backdrop = (f'<rect x="1" y="1" width="{WIDTH - 2}" height="{height - 2}" rx="14" fill="{theme.bg}" '
                f'stroke="{theme.ink}" stroke-opacity=".6"/>')
    alt = "The Walls: " + "; ".join(
        f"{w['name']} ({w['holds']}): " + ", ".join(t["name"] for t in w["tools"]) for w in walls)
    return document(WIDTH, height, f"<defs>{''.join(defs)}</defs>" + backdrop + "".join(parts), title=alt)
