"""'Beyond the stack': Eren in braille dots, pointing at a horizon of logos over a dotted sea."""
from __future__ import annotations

import math
from typing import Dict, List, Tuple

import numpy as np

from .braille import CELL_H, CELL_W, DOT_SIZE, DOT_X, DOT_Y, dot_rows
from .icons import Icon, draw_player
from .svg import document, num, text

WIDTH = 860
PAD = 28            # card inset of the portrait (left and top)
EDGE = 36           # right margin for logos and text
LOGO = 34
WAVE_LEN = 56.0     # wavelength of the sea, px; the drift moves exactly one wavelength
WAVE_STEP = 7.0     # dot spacing along a wave

STYLE = (
    ".a{opacity:0;animation:in .5s ease-out forwards}"
    ".rise{opacity:0;animation:rise .7s ease-out forwards}"
    ".sea{animation:drift 6s linear infinite}"
    ".sea2{animation-duration:9s}.sea3{animation-duration:12s}"
    "@keyframes in{to{opacity:1}}"
    "@keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}"
    f"@keyframes drift{{to{{transform:translateX(-{num(WAVE_LEN)}px)}}}}"
    "@media (prefers-reduced-motion:reduce){.a,.rise{animation:none;opacity:1}.sea{animation:none}}"
)


def dot_xy(gx: int, gy: int, x0: float, y0: float) -> Tuple[float, float]:
    """Pixel centre of dot (gx, gy) in a braille grid drawn at (x0, y0)."""
    return x0 + (gx // 2) * CELL_W + DOT_X[gx % 2], y0 + (gy // 4) * CELL_H + DOT_Y[gy % 4]


def _dots(points: List[Tuple[float, float]]) -> str:
    return "".join(f"M{num(x)} {num(y)}h0" for x, y in points)


def _wave_row(x_from: float, x_to: float, y: float, amp: float, phase: float) -> str:
    pts = []
    x = x_from
    while x <= x_to:
        pts.append((x, y + amp * math.sin((x / WAVE_LEN) * 2 * math.pi + phase)))
        x += WAVE_STEP
    return _dots(pts)


def render_hero(card: Dict, grid: np.ndarray, tip: Tuple[int, int], icons: Dict[str, Icon], theme) -> str:
    """card = {title, role, caption, horizon: [{name, icon|mono}]}; tip = fingertip from braille.fingertip."""
    rows = grid.shape[0] // 4
    height = int(PAD + rows * CELL_H)
    tx, ty = dot_xy(tip[0], tip[1], PAD, PAD)
    hx = tx + 10                      # horizon starts just past the fingertip
    parts: List[str] = [
        f'<rect x="1" y="1" width="{WIDTH - 2}" height="{height - 2}" rx="14" fill="{theme.bg}" '
        f'stroke="{theme.ink}" stroke-opacity=".6"/>',
        f'<clipPath id="card"><rect x="1" y="1" width="{WIDTH - 2}" height="{height - 2}" rx="14"/></clipPath>',
        '<g clip-path="url(#card)">',
    ]

    # the sea: three rows of dotted waves below the horizon, smaller and calmer near it
    sea_top = ty + 46
    for i, (gap, amp, size, op) in enumerate(((0, 2.0, 1.6, .45), (22, 3.0, 2.0, .6), (48, 4.0, 2.4, .75))):
        d = _wave_row(hx - WAVE_LEN, WIDTH + WAVE_LEN, sea_top + gap, amp, i * 1.7)
        parts.append(
            f'<path class="sea sea{i + 1}" d="{d}" stroke="{theme.ink}" stroke-opacity="{op}" '
            f'stroke-width="{num(size)}" stroke-linecap="round" fill="none"/>'
        )

    # the horizon: dots from the fingertip to the right edge
    horizon = []
    x = hx
    while x <= WIDTH - 12:
        horizon.append((x, ty))
        x += 6
    parts.append(f'<path id="horizon" d="{_dots(horizon)}" stroke="{theme.accent}" stroke-width="2" '
                 f'stroke-linecap="round" fill="none"/>')

    # Eren, row by row
    for i, d in enumerate(dot_rows(grid, PAD, PAD)):
        if d:
            parts.append(
                f'<path class="a" style="animation-delay:{num(i * 0.04)}s" d="{d}" stroke="{theme.ink}" '
                f'stroke-width="{num(DOT_SIZE)}" stroke-linecap="round" fill="none"/>'
            )
    parts.append("</g>")

    # the stack, rising one by one on the horizon
    tools = card["horizon"]
    start = rows * 0.04 + 0.2
    span = (WIDTH - EDGE - LOGO / 2) - (hx + 22 + LOGO / 2)
    step = span / max(len(tools) - 1, 1)
    for i, tool in enumerate(tools):
        cx = hx + 22 + LOGO / 2 + i * step
        cy = ty - 8 - LOGO / 2
        delay = f"animation-delay:{num(start + i * 0.25)}s"
        parts.append(draw_player(icons.get(tool.get("icon", "")), tool.get("mono", tool["name"][:2]),
                                 cx, cy, LOGO, theme, cls="rise", style=delay))
        parts.append(text(cx, ty + 20, tool["name"], size=8, fill=theme.muted, anchor="middle"))

    # title block, bottom right
    right = WIDTH - EDGE
    base = height - 34
    parts.append(text(right, base - 64, card["title"].upper(), size=30, fill=theme.ink, weight="800",
                      anchor="end", spacing=2))
    parts.append(text(right, base - 36, card["role"], size=13, fill=theme.accent, anchor="end"))
    parts.append(text(right, base, card["caption"], size=15, fill=theme.text, anchor="end", italic=True))

    names = ", ".join(t["name"] for t in tools)
    alt = f"{card['title']}: braille Eren pointing past the sea at {names}. {card['caption']}"
    return document(WIDTH, height, "".join(parts), title=alt, style=STYLE)
