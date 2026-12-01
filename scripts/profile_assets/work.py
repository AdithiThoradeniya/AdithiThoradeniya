"""Projects, one row card each.

Kept from the old log rows because the shape works: a numbered list that scans in a second.
Made plainer: no rotated stamps, no in-world column headings, a real one line description,
and a status pill instead of a rubber stamp.
"""
from __future__ import annotations

from typing import Dict, List

from .svg import document, num, text, text_width

WIDTH = 860
ROW_H = 86
PAD = 30
MARKER_W = 4          # the accent bar down the left edge
OPEN_STATUS = "in progress"


def render_row(item: Dict, theme) -> str:
    """item = {title, blurb, stack, status}."""
    open_ = item["status"] == OPEN_STATUS
    pill = theme.open_ if open_ else theme.accent
    label = item["status"].upper()

    pill_w = text_width(label, 10) + 26
    pill_x = WIDTH - PAD - pill_w

    parts: List[str] = [
        f'<rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{ROW_H - 1}" rx="12" '
        f'fill="{theme.panel}" stroke="{theme.border}"/>',
        f'<rect x="10" y="16" width="{MARKER_W}" height="{ROW_H - 32}" rx="{MARKER_W / 2}" '
        f'fill="{pill}"/>',
        text(PAD, 34, item["title"], size=17, fill=theme.ink, weight="800"),
        text(PAD, 55, item["blurb"], size=12.5, fill=theme.text),
        text(PAD, 73, item["stack"].upper(), size=9.5, fill=theme.muted, weight="700", spacing=1.4),
        f'<rect x="{num(pill_x)}" y="21" width="{num(pill_w)}" height="22" rx="11" '
        f'fill="none" stroke="{pill}" stroke-width="1.4"/>',
        text(pill_x + pill_w / 2, 36, label, size=10, fill=pill, weight="700",
             anchor="middle", spacing=1.2),
    ]
    title = f"{item['title']} ({item['status']}): {item['blurb']} Built with {item['stack']}."
    return document(WIDTH, ROW_H, "".join(parts), title=title)
