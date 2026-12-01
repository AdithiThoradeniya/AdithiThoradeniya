"""Projects as a Survey Corps mission log: a header card plus one row card per expedition."""
from __future__ import annotations

from typing import Dict, List

from .svg import document, num, text, text_width

WIDTH = 860
ROW_H = 64
COL_NO, COL_TITLE, COL_STACK, COL_RIGHT = 28, 112, 360, WIDTH - 30


def render_header(title: str, subtitle: str, theme) -> str:
    h = 140
    parts = [
        f'<rect x="1" y="1" width="{WIDTH - 2}" height="{h - 2}" rx="14" fill="{theme.bg}" '
        f'stroke="{theme.ink}" stroke-opacity=".6"/>',
        text(COL_NO, 40, "SURVEY CORPS · MISSION LOG", size=11, fill=theme.accent, weight="700", spacing=3),
        text(COL_NO, 74, title.upper(), size=26, fill=theme.ink, weight="800", spacing=1),
        text(COL_NO, 96, subtitle, size=13, fill=theme.muted),
        text(COL_NO, h - 14, "NO.", size=10, fill=theme.muted, spacing=2),
        text(COL_TITLE, h - 14, "EXPEDITION", size=10, fill=theme.muted, spacing=2),
        text(COL_STACK, h - 14, "EQUIPMENT", size=10, fill=theme.muted, spacing=2),
        text(COL_RIGHT, h - 14, "STATUS", size=10, fill=theme.muted, anchor="end", spacing=2),
    ]
    return document(WIDTH, h, "".join(parts), title=f"{title}: {subtitle}")


def render_row(exp: Dict, theme) -> str:
    """exp = {number, title, stack, status}; status 'classified' draws a dashed brown stamp."""
    mid = ROW_H / 2
    classified = exp["status"] == "classified"
    colour = theme.accent if classified else theme.ink
    label = exp["status"].upper()
    parts: List[str] = [
        f'<rect x="1" y="3" width="{WIDTH - 2}" height="{ROW_H - 6}" rx="10" fill="{theme.surface}" '
        f'stroke="{theme.ink}" stroke-opacity=".35"/>',
        text(COL_NO, mid + 5, f"No.{exp['number']}", size=13, fill=theme.muted, weight="700"),
        text(COL_TITLE, mid + 6, exp["title"], size=17, fill=theme.ink, weight="800"),
        text(COL_STACK, mid + 5, exp["stack"], size=13, fill=theme.text),
    ]
    stamp_w = text_width(label, 12) + 2 * 12 + len(label) * 2
    sx = COL_RIGHT - stamp_w
    dash = ' stroke-dasharray="5 3"' if classified else ""
    parts.append(
        f'<g transform="rotate(-5 {num(sx + stamp_w / 2)} {num(mid)})">'
        f'<rect x="{num(sx)}" y="{num(mid - 14)}" width="{num(stamp_w)}" height="28" rx="4" fill="none" '
        f'stroke="{colour}" stroke-width="2"{dash}/>'
        + text(sx + stamp_w / 2, mid + 5, label, size=12, fill=colour, weight="800", anchor="middle", spacing=2)
        + "</g>"
    )
    title = f"Expedition No.{exp['number']}: {exp['title']} ({exp['status']})"
    return document(WIDTH, ROW_H, "".join(parts), title=title)
