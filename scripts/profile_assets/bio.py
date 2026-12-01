"""The bio: a dark banner of short labelled points rather than a paragraph.

Teal, with values in paper and labels in a shaded paper. Nothing behind the text: the
panel is a flat gradient between two teals, so the facts are the only thing on it.
Two columns, so five or six facts stay one glance deep instead of a wall of text.
"""
from __future__ import annotations

from typing import Dict, List

from .svg import document, num, text, text_width

WIDTH = 860
PAD = 34
ROW_H = 32
LABEL = 9
VALUE = 13
BULLET_R = 3.2
LABEL_GAP = 14
COL_GAP = 26
GRADIENT_ID = "bioField"


def render_bio(points: List[Dict], theme) -> str:
    """points = [{label, value}, ...], laid out down the left column then the right."""
    rows = (len(points) + 1) // 2
    col_w = (WIDTH - 2 * PAD - COL_GAP) / 2
    label_w = max((text_width(p["label"].upper(), LABEL) + 1.6 * len(p["label"])
                   for p in points), default=0)
    height = PAD * 2 + rows * ROW_H

    body: List[str] = [
        f'<defs><linearGradient id="{GRADIENT_ID}" x1="0" y1="0" x2="1" y2="0.7">'
        f'<stop offset="0" stop-color="{theme.banner.top}"/>'
        f'<stop offset="1" stop-color="{theme.banner.bottom}"/></linearGradient></defs>',
        f'<rect width="{WIDTH}" height="{num(height)}" rx="16" fill="url(#{GRADIENT_ID})"/>',
    ]

    for i, point in enumerate(points):
        col, row = divmod(i, rows)
        x = PAD + col * (col_w + COL_GAP)
        y = PAD + row * ROW_H + 16
        body.append(f'<circle cx="{num(x + BULLET_R)}" cy="{num(y - 4)}" r="{num(BULLET_R)}" '
                    f'fill="{theme.banner.bullet}"/>')
        body.append(text(x + BULLET_R + LABEL_GAP, y, point["label"].upper(), size=LABEL,
                         fill=theme.banner.label, weight="700", spacing=1.6))
        body.append(text(x + BULLET_R + LABEL_GAP + label_w + 14, y, point["value"],
                         size=VALUE, fill=theme.banner.value, weight="600"))

    alt = "; ".join(f"{p['label']}: {p['value']}" for p in points)
    return document(WIDTH, round(height), "".join(body), title=alt)
