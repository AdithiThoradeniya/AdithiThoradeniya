"""Section divider: a giant dotted head peeking over a dotted wall, eyes blinking."""
from __future__ import annotations

from typing import List, Tuple

from .svg import document, num

WIDTH, HEIGHT = 860, 160
WALL_TOP = 104
HEAD_CX, HEAD_CY, HEAD_R = 430.0, 150.0, 128.0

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
            x += 5
        y += 4
        row += 1
    parts.append(f'<path d="{_dots(head)}" stroke="{theme.ink}" stroke-opacity=".55" stroke-width="2.2" '
                 f'stroke-linecap="round" fill="none"/>')

    # brow ridge and eyes (sockets in cream, pupils in ink)
    for side in (-1, 1):
        ex = HEAD_CX + side * 40
        parts.append(f'<path d="M{num(ex - 26)} 66Q{num(ex - side * 6)} 50 {num(ex + 26)} 64" '
                     f'stroke="{theme.ink}" stroke-width="5" stroke-linecap="round" fill="none"/>')
        parts.append(f'<g class="eye"><ellipse cx="{num(ex)}" cy="82" rx="21" ry="12" fill="{theme.bg}" '
                     f'stroke="{theme.ink}" stroke-width="2.4"/>'
                     f'<circle cx="{num(ex - side * 5)}" cy="83" r="6.5" fill="{theme.ink}"/></g>')

    # fingers gripping the top of the wall
    for hand_x in (HEAD_CX - 196, HEAD_CX + 152):
        for f in range(4):
            parts.append(f'<rect x="{num(hand_x + f * 11)}" y="{WALL_TOP - 14}" width="10" height="24" rx="5" '
                         f'fill="{theme.bg}" stroke="{theme.ink}" stroke-width="2"/>')

    # the wall: staggered rows of brick dashes
    for i, y in enumerate(range(WALL_TOP + 4, HEIGHT, 9)):
        offset = 0 if i % 2 == 0 else 9
        parts.append(f'<line x1="{-offset}" y1="{y}" x2="{WIDTH}" y2="{y}" stroke="{theme.ink}" '
                     f'stroke-opacity=".35" stroke-width="2.4" stroke-dasharray="16 4"/>')
    parts.append(f'<line x1="0" y1="{WALL_TOP}" x2="{WIDTH}" y2="{WALL_TOP}" stroke="{theme.ink}" stroke-width="2"/>')
    parts.append("</g>")
    return document(WIDTH, HEIGHT, "".join(parts),
                    title="Divider: a giant titan peeks over a dotted wall", style=STYLE)
