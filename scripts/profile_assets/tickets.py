"""'Call a hero' slips for the contact links: navy body, red spotted stub."""
from __future__ import annotations

from typing import Dict

from .svg import document, text

WIDTH, HEIGHT = 410, 150
PERF_X = 300  # perforation between slip body and stub
NOTCH_R = 11
SPOTS = ((322, 30, 7), (388, 26, 5), (330, 128, 6), (392, 120, 8), (360, 18, 4))


def render_ticket(ticket: Dict, theme) -> str:
    """ticket = {id, title, detail}."""
    mask_id = f"m-{ticket['id']}"
    stub_cx = (PERF_X + WIDTH) / 2
    spots = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{theme.spot}"/>' for x, y, r in SPOTS)
    body = (
        f'<defs><mask id="{mask_id}"><rect width="{WIDTH}" height="{HEIGHT}" fill="#fff"/>'
        f'<circle cx="{PERF_X}" cy="4" r="{NOTCH_R}" fill="#000"/>'
        f'<circle cx="{PERF_X}" cy="{HEIGHT - 4}" r="{NOTCH_R}" fill="#000"/></mask>'
        f'<clipPath id="c-{ticket["id"]}"><rect x="4" y="4" width="{WIDTH - 8}" height="{HEIGHT - 8}" rx="12"/></clipPath></defs>'
        f'<g mask="url(#{mask_id})">'
        f'<rect x="4" y="4" width="{WIDTH - 8}" height="{HEIGHT - 8}" rx="12" fill="{theme.bg}"/>'
        f'<g clip-path="url(#c-{ticket["id"]})"><rect x="{PERF_X}" y="4" width="{WIDTH - PERF_X}" '
        f'height="{HEIGHT - 8}" fill="{theme.accent}"/>{spots}</g>'
        f'<rect x="4" y="4" width="{WIDTH - 8}" height="{HEIGHT - 8}" rx="12" fill="none" '
        f'stroke="{theme.accent}" stroke-width="1.5"/>'
        f'<line x1="{PERF_X}" y1="{4 + NOTCH_R}" x2="{PERF_X}" y2="{HEIGHT - 4 - NOTCH_R}" '
        f'stroke="{theme.ink}" stroke-width="1.5" stroke-dasharray="4 5"/></g>'
        + text(28, 38, "CALL A HERO", size=11, fill=theme.accent, weight="700", spacing=4)
        + text(28, 80, ticket["title"], size=28, fill=theme.ink, weight="800")
        + text(28, 104, ticket["detail"], size=13, fill=theme.text)
        + text(28, 130, "PARIS · ANY TIME, DAY OR NIGHT", size=9, fill=theme.muted, spacing=1)
        + text(stub_cx, 64, "MEET AT", size=10, fill=theme.ink, weight="700", anchor="middle", spacing=2)
        + text(stub_cx, 90, "EIFFEL", size=18, fill=theme.ink, weight="800", anchor="middle", spacing=2)
        + text(stub_cx, 108, "TOWER", size=10, fill=theme.ink, weight="700", anchor="middle", spacing=3)
    )
    return document(WIDTH, HEIGHT, body, title=f"Call a hero: {ticket['title']}, {ticket['detail']}")
