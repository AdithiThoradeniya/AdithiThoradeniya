"""Contact details as pills, one SVG each so the README can link them.

Every pill is rendered at the same width, so two of them side by side line up into a
column rather than ending wherever their text happens to stop.
"""
from __future__ import annotations

from typing import Dict, Iterable

from .svg import document, num, text, text_width

HEIGHT = 44
PAD_X = 16
LABEL = 9
VALUE = 12
GAP = 10           # between label and value
SPACING = 1.6


def _label_w(item: Dict) -> float:
    return text_width(item["label"].upper(), LABEL) + SPACING * len(item["label"])


def pill_width(item: Dict) -> int:
    return round(2 * PAD_X + _label_w(item) + GAP + text_width(item["value"], VALUE))


def common_width(items: Iterable[Dict]) -> int:
    """The width every pill is drawn at: the widest one."""
    return max(pill_width(i) for i in items)


def render_pill(item: Dict, theme, width: int = 0) -> str:
    """item = {id, label, value}. Pass `width` to line several pills up."""
    pill = theme.pill
    width = width or pill_width(item)
    mid = HEIGHT / 2

    parts = [
        f'<rect x="0.75" y="0.75" width="{num(width - 1.5)}" height="{HEIGHT - 1.5}" '
        f'rx="{num((HEIGHT - 1.5) / 2)}" fill="{pill.fill}" stroke="{pill.line}" '
        f'stroke-width="1.5"/>',
        text(PAD_X, mid + 4, item["label"].upper(), size=LABEL, fill=pill.label,
             weight="700", spacing=SPACING),
        text(PAD_X + _label_w(item) + GAP, mid + 4.5, item["value"], size=VALUE,
             fill=pill.value, weight="600"),
    ]
    return document(width, HEIGHT, "".join(parts), title=f"{item['label']}: {item['value']}")
