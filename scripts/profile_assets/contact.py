"""Contact details as plain links: an icon in a small circle, a bold label, the value below.

One SVG per link so the README can wrap each in its own <a>. Nothing is painted behind
them, so they sit straight on the page; that is why there is a light and a dark version,
each with text coloured for its own page.
"""
from __future__ import annotations

from typing import Dict

from .svg import document, esc, num

SANS = "'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
SANS_W = 0.52      # average advance as a fraction of font size: Segoe UI measures ~0.47,
                   # Helvetica a little wider, so this leaves room for both
HEIGHT = 42
BADGE = 32         # icon circle diameter
GAP = 10           # circle to text
LABEL = 13
VALUE = 12
TAIL = 4           # spare room after the text so estimates never clip it


def _glyph(kind: str, colour: str) -> str:
    """The mark inside the circle, drawn around (0, 0) and about 14 px across."""
    stroke = f'fill="none" stroke="{colour}" stroke-width="1.6" stroke-linejoin="round"'
    if kind == "email":
        return f'<rect x="-7" y="-5" width="14" height="10" rx="1.6" {stroke}/>' \
               f'<path d="M-6 -4 0 .8 6 -4" {stroke} stroke-linecap="round"/>'
    if kind == "linkedin":
        return (f'<text x="0" y="4.6" font-family="{esc(SANS)}" font-size="13.5" '
                f'font-weight="700" text-anchor="middle" fill="{colour}">in</text>')
    # Anything else gets a globe: a web address.
    return (f'<circle r="6.5" {stroke}/><ellipse rx="2.9" ry="6.5" {stroke}/>'
            f'<path d="M-6.5 0h13" {stroke}/>')


def link_width(item: Dict) -> int:
    widest = max(len(item["label"]) * LABEL, len(item["value"]) * VALUE) * SANS_W
    return round(BADGE + GAP + widest + TAIL)


def render_link(item: Dict, theme) -> str:
    """item = {id, label, value}; id picks the icon (email, linkedin, otherwise a globe)."""
    c = theme.link
    width = link_width(item)
    mid = HEIGHT / 2
    x = BADGE + GAP
    sans = f'font-family="{esc(SANS)}"'
    parts = [
        f'<circle cx="{num(BADGE / 2)}" cy="{num(mid)}" r="{num(BADGE / 2)}" fill="{c.badge}"/>',
        f'<g transform="translate({num(BADGE / 2)} {num(mid)})">{_glyph(item["id"], c.glyph)}</g>',
        f'<text x="{x}" y="{num(mid - 3)}" {sans} font-size="{LABEL}" font-weight="700" '
        f'fill="{c.label}">{esc(item["label"])}</text>',
        f'<text x="{x}" y="{num(mid + 14)}" {sans} font-size="{VALUE}" '
        f'fill="{c.value}">{esc(item["value"])}</text>',
    ]
    return document(width, HEIGHT, "".join(parts), title=f"{item['label']}: {item['value']}")
