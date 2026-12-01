"""Section divider: a giant dotted head peeking over a dotted wall, eyes blinking."""
from __future__ import annotations

from typing import List, Tuple

from .svg import document, num

WIDTH, HEIGHT = 860, 150
WALL_TOP = 96
HEAD_CX, HEAD_CY, HEAD_R = 430.0, 112.0, 74.0

STYLE = (
    ".eye{transform-box:fill-box;transform-origin:center;animation:blink 5s infinite}"
    "@keyframes blink{0%,90%,100%{transform:scaleY(1)}94%{transform:scaleY(.08)}}"
    "@media (prefers-reduced-motion:reduce){.eye{animation:none}}"
)


def _dots(points: List[Tuple[float, float]]) -> str:
    return "".join(f"M{num(x)} {num(y)}h0" for x, y in points)


def render_breach(theme) -> str:
    parts: List[str] = [
        f'<rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="14" fill="{theme.bg}"/>',
        f'<clipPath id="breach"><rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="14"/></clipPath>',
        '<g clip-path="url(#breach)">',
    ]

    # the head: a dot-filled dome above the wall, denser towards its right side for shading
    head = []
    y = HEAD_CY - HEAD_R + 4
    row = 0
    while y < WALL_TOP:
        x = HEAD_CX - HEAD_R + (row % 2) * 3
        while x <= HEAD_CX + HEAD_R:
            if (x - HEAD_CX) ** 2 + (y - HEAD_CY) ** 2 <= HEAD_R ** 2:
                head.append((x, y))
            x += 6
        y += 5
        row += 1
    parts.append(f'<path d="{_dots(head)}" stroke="{theme.ink}" stroke-opacity=".55" stroke-width="2.2" '
                 f'stroke-linecap="round" fill="none"/>')

    # brow ridge and eyes (sockets in cream, pupils in ink)
    for side in (-1, 1):
        ex = HEAD_CX + side * 26
        parts.append(f'<path d="M{num(ex - 17)} {num(66 - side * 0)}Q{num(ex)} 56 {num(ex + 17)} 66" '
                     f'stroke="{theme.ink}" stroke-width="4" stroke-linecap="round" fill="none"/>')
        parts.append(f'<g class="eye"><ellipse cx="{num(ex)}" cy="78" rx="14" ry="9" fill="{theme.bg}" '
                     f'stroke="{theme.ink}" stroke-width="2"/>'
                     f'<circle cx="{num(ex + side * -3)}" cy="79" r="4.5" fill="{theme.ink}"/></g>')

    # fingers gripping the top of the wall
    for hand_x in (HEAD_CX - 128, HEAD_CX + 104):
        for f in range(4):
            parts.append(f'<rect x="{num(hand_x + f * 7)}" y="{WALL_TOP - 9}" width="6" height="14" rx="3" '
                         f'fill="{theme.bg}" stroke="{theme.ink}" stroke-width="1.6"/>')

    # the wall: staggered rows of brick dashes
    for i, y in enumerate(range(WALL_TOP + 4, HEIGHT, 9)):
        offset = 0 if i % 2 == 0 else 9
        parts.append(f'<line x1="{-offset}" y1="{y}" x2="{WIDTH}" y2="{y}" stroke="{theme.ink}" '
                     f'stroke-opacity=".5" stroke-width="3" stroke-dasharray="14 4"/>')
    parts.append(f'<line x1="0" y1="{WALL_TOP}" x2="{WIDTH}" y2="{WALL_TOP}" stroke="{theme.ink}" stroke-width="2"/>')
    parts.append("</g>")
    return document(WIDTH, HEIGHT, "".join(parts),
                    title="Divider: a giant titan peeks over a dotted wall", style=STYLE)
