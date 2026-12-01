"""Scout Regiment enlistment slips for the contact links."""
from __future__ import annotations

from typing import Dict

from .svg import document, text

WIDTH, HEIGHT = 410, 150
PERF_X = 300  # perforation between slip body and stub
NOTCH_R = 11


def render_ticket(ticket: Dict, theme) -> str:
    """ticket = {id, title, detail}."""
    mask_id = f"m-{ticket['id']}"
    stub_cx = (PERF_X + WIDTH) / 2
    body = (
        f'<defs><mask id="{mask_id}"><rect width="{WIDTH}" height="{HEIGHT}" fill="#fff"/>'
        f'<circle cx="{PERF_X}" cy="4" r="{NOTCH_R}" fill="#000"/>'
        f'<circle cx="{PERF_X}" cy="{HEIGHT - 4}" r="{NOTCH_R}" fill="#000"/></mask></defs>'
        f'<g mask="url(#{mask_id})">'
        f'<rect x="4" y="4" width="{WIDTH - 8}" height="{HEIGHT - 8}" rx="12" fill="{theme.bg}" '
        f'stroke="{theme.ink}" stroke-width="1.5"/>'
        f'<rect x="{PERF_X}" y="4" width="{WIDTH - 4 - PERF_X}" height="{HEIGHT - 8}" fill="{theme.surface}"/>'
        f'<line x1="{PERF_X}" y1="{4 + NOTCH_R}" x2="{PERF_X}" y2="{HEIGHT - 4 - NOTCH_R}" '
        f'stroke="{theme.muted}" stroke-width="1.5" stroke-dasharray="4 5"/></g>'
        + text(28, 38, "ENLIST", size=11, fill=theme.accent, weight="700", spacing=4)
        + text(28, 80, ticket["title"], size=28, fill=theme.ink, weight="800")
        + text(28, 104, ticket["detail"], size=13, fill=theme.text)
        + text(28, 130, "SCOUT REGIMENT · VOLUNTEERS WELCOME", size=9, fill=theme.muted, spacing=1)
        + text(stub_cx, 62, "REPORT TO", size=10, fill=theme.muted, anchor="middle", spacing=2)
        + text(stub_cx, 88, "TROST", size=18, fill=theme.accent, weight="800", anchor="middle", spacing=3)
        + text(stub_cx, 108, "DISTRICT", size=9, fill=theme.muted, anchor="middle", spacing=2)
    )
    return document(WIDTH, HEIGHT, body, title=f"Enlist: {ticket['title']}, {ticket['detail']}")
