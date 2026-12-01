"""Divider: a dark bug, a spinning spotted yo-yo, a purified white butterfly."""
from __future__ import annotations

from .motifs import butterfly, stars, yoyo
from .svg import document, text

WIDTH, HEIGHT = 860, 110
MID = 52

STYLE = (
    ".flap{transform-box:fill-box;transform-origin:center;animation:flap .45s ease-in-out infinite alternate}"
    ".spin{transform-box:fill-box;transform-origin:center;animation:spin 2.4s linear infinite}"
    ".tw{animation:tw 3s ease-in-out infinite}"
    "@keyframes flap{to{transform:scaleX(.35)}}"
    "@keyframes spin{to{transform:rotate(360deg)}}"
    "@keyframes tw{50%{opacity:.2}}"
    "@media (prefers-reduced-motion:reduce){.flap,.spin,.tw{animation:none}}"
)


def render_purify(theme) -> str:
    body = (
        f'<rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="14" fill="{theme.bg}"/>'
        + stars(20, 10, 840, 100, 26, 5, theme)
        + f'<line x1="40" y1="{MID}" x2="{WIDTH - 40}" y2="{MID}" stroke="{theme.muted}" stroke-opacity=".6" '
        f'stroke-width="1.6" stroke-dasharray="1 6" stroke-linecap="round"/>'
        + butterfly(220, MID, 40, theme.akuma, cls="flap")
        + text(220, MID + 40, "BUG", size=10, fill=theme.akuma, weight="700", anchor="middle", spacing=3)
        + yoyo(WIDTH / 2, MID, 24, theme, cls="spin")
        + butterfly(640, MID, 40, theme.ink, cls="flap")
        + text(640, MID + 40, "FIXED", size=10, fill=theme.ink, weight="700", anchor="middle", spacing=3)
    )
    return document(WIDTH, HEIGHT, body, title="Divider: a dark bug passes a spotted yo-yo and flies off white",
                    style=STYLE)
