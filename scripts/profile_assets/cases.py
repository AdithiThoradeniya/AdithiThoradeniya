"""Projects as akuma case files: a header card plus one row card per case."""
from __future__ import annotations

from typing import Dict, List

from .motifs import butterfly
from .svg import document, num, text, text_width

WIDTH = 860
ROW_H = 64
COL_NO, COL_TITLE, COL_STACK, COL_RIGHT = 28, 118, 360, WIDTH - 30


def render_header(title: str, subtitle: str, theme) -> str:
    h = 140
    parts = [
        f'<rect x="1" y="1" width="{WIDTH - 2}" height="{h - 2}" rx="14" fill="{theme.bg}" '
        f'stroke="{theme.accent}" stroke-opacity=".7"/>',
        text(COL_NO, 40, "PARIS · NIGHT PATROL LOG", size=11, fill=theme.accent, weight="700", spacing=3),
        text(COL_NO, 74, title.upper(), size=26, fill=theme.ink, weight="800", spacing=1),
        text(COL_NO, 96, subtitle, size=13, fill=theme.muted),
        text(COL_NO, h - 14, "CASE", size=10, fill=theme.muted, spacing=2),
        text(COL_TITLE, h - 14, "BUG", size=10, fill=theme.muted, spacing=2),
        text(COL_STACK, h - 14, "TOOLS USED", size=10, fill=theme.muted, spacing=2),
        text(COL_RIGHT, h - 14, "STATUS", size=10, fill=theme.muted, anchor="end", spacing=2),
    ]
    return document(WIDTH, h, "".join(parts), title=f"{title}: {subtitle}")


def render_row(case: Dict, theme) -> str:
    """case = {number, title, stack, status}; status 'purified' or 'in progress'."""
    mid = ROW_H / 2
    purified = case["status"] == "purified"
    colour = theme.ink if purified else theme.akuma
    label = case["status"].upper()
    parts: List[str] = [
        f'<rect x="1" y="3" width="{WIDTH - 2}" height="{ROW_H - 6}" rx="10" fill="{theme.surface}" '
        f'stroke="{theme.accent}" stroke-opacity=".35"/>',
        text(COL_NO, mid + 5, f"Case {case['number']:02d}", size=13, fill=theme.muted, weight="700"),
        text(COL_TITLE, mid + 6, case["title"], size=17, fill=theme.ink, weight="800"),
        text(COL_STACK, mid + 5, case["stack"], size=13, fill=theme.text),
    ]
    stamp_w = text_width(label, 12) + 24 + len(label) * 2
    sx = COL_RIGHT - stamp_w
    dash = "" if purified else ' stroke-dasharray="5 3"'
    parts.append(
        f'<rect x="{num(sx)}" y="{num(mid - 14)}" width="{num(stamp_w)}" height="28" rx="14" fill="none" '
        f'stroke="{colour}" stroke-width="2"{dash}/>'
        + text(sx + stamp_w / 2, mid + 5, label, size=12, fill=colour, weight="800", anchor="middle", spacing=2)
    )
    parts.append(butterfly(sx - 22, mid, 22, colour))
    title = f"Case {case['number']:02d}: {case['title']} ({case['status']})"
    return document(WIDTH, ROW_H, "".join(parts), title=title)
