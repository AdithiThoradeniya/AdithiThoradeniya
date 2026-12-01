"""The banner at the top: a grain sea on the left, the name and details on the right.

The sea is drawn in the same round dot grain as the figure by the contact details: rows
of dots riding sine waves, nearer rows bigger, brighter and faster, so the water rolls
toward the reader. A dotted moon and a few gulls hang over it. Beyond the walls there is
the sea, and that is as loud as the reference gets.

Every wave row is drawn one wavelength longer than the panel and slides left by exactly
one wavelength per loop, so the motion repeats with no seam. All motion stops under
prefers-reduced-motion.
"""
from __future__ import annotations

import math
from typing import Dict, List, Tuple

from .svg import document, esc, num, text, text_width

WIDTH = 860
HEIGHT = 236
RIGHT = WIDTH - 40           # right edge of the text block
SANS = "'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"

SEA_W = 540                  # how far right the water reaches before it fades out
HORIZON = 112
ROWS = 9
BODY = 3                     # fainter grain lines under each crest, giving the water body

# Moon: a dithered disc, lit from the right.
MOON_X, MOON_Y, MOON_R = 92, 50, 21

# Gulls: (x, y, size, flap period s, bob delay s)
GULLS = ((210, 46, 17, 1.2, 0.0), (252, 66, 12, 1.0, 2.1), (178, 76, 10, 1.1, 3.6))

GRADIENT_ID = "bnField"
FADE_ID = "bnFade"
MASK_ID = "bnSea"


def _row(k: int, theme) -> Tuple[str, str]:
    """Wave row k (0 at the horizon, ROWS - 1 nearest the reader): (markup, css)."""
    t = k / (ROWS - 1)
    depth = t ** 1.6
    y0 = HORIZON + depth * (HEIGHT - HORIZON - 22)
    wavelength = 70 + 90 * t
    amplitude = 1.2 + 6.5 * t
    pitch = 4.2 + 3.6 * t
    dot = 1.4 + 1.8 * t
    seconds = 9 - 5 * t
    colour = theme.banner.label if k >= ROWS - 2 else theme.banner.bullet
    opacity = 0.22 + 0.6 * t

    # A whole number of dots per wavelength, so the loop lands exactly on itself.
    per_wave = max(1, round(wavelength / pitch))
    pitch = wavelength / per_wave
    span = SEA_W + wavelength
    phase = k * 1.3
    gap = (HEIGHT - HORIZON) / ROWS / (BODY + 1)
    lines = []
    for j in range(BODY + 1):
        d = "".join(
            f"M{num(i * pitch)} "
            f"{num(y0 + j * gap + amplitude * math.sin(2 * math.pi * i / per_wave + phase))}h0"
            # Body lines stagger by half a dot, so the grain does not form columns.
            for i in range(int(span / pitch) + 1)
        ) if j == 0 else "".join(
            f"M{num(i * pitch + (pitch / 2 if j % 2 else 0))} "
            f"{num(y0 + j * gap + amplitude * math.sin(2 * math.pi * (i + (0.5 if j % 2 else 0)) / per_wave + phase))}h0"
            for i in range(int(span / pitch) + 1)
        )
        fade = 1 if j == 0 else 0.42 / j
        size = dot if j == 0 else dot * 0.75
        lines.append(f'<path d="{d}" stroke="{colour}" stroke-opacity="{num(opacity * fade)}" '
                     f'stroke-width="{num(size)}" stroke-linecap="round" fill="none"/>')
    return (
        f'<g class="bw{k}">{"".join(lines)}</g>',
        f".bw{k}{{animation:bw{k} {num(seconds)}s linear infinite}}"
        f"@keyframes bw{k}{{to{{transform:translateX(-{num(wavelength)}px)}}}}",
    )


def _moon(colour: str) -> str:
    """A crescent of dots on a staggered lattice, its shadowed part only faintly there."""
    step = 3.2
    lit: List[str] = []
    dark: List[str] = []
    n = int(MOON_R / step) + 1
    shadow_x = -MOON_R * 0.5          # the shadow disc, nudged left: lit from the right
    for j in range(-n, n + 1):
        for i in range(-n, n + 1):
            x, y = i * step + (step / 2 if j % 2 else 0), j * step
            if x * x + y * y > MOON_R * MOON_R:
                continue
            dot = f"M{num(MOON_X + x)} {num(MOON_Y + y)}h0"
            in_shadow = (x - shadow_x) ** 2 + y * y < (MOON_R * 0.92) ** 2
            (dark if in_shadow else lit).append(dot)
    return "".join(
        f'<path d="{"".join(dots)}" stroke="{colour}" stroke-opacity="{alpha}" '
        f'stroke-width="2.1" stroke-linecap="round" fill="none"/>'
        for dots, alpha in ((dark, "0.14"), (lit, "0.85"))
    )


def _gull(x: float, y: float, size: float, period: float, delay: float, colour: str) -> str:
    """Two curved strokes hinged at (0, 0); squashing Y about the hinge flaps them."""
    s = size / 2
    wing = f"M{num(-s)} {num(s * 0.25)}Q{num(-s * 0.5)} {num(-s * 0.55)} 0 0" \
           f"Q{num(s * 0.5)} {num(-s * 0.55)} {num(s)} {num(s * 0.25)}"
    return (
        f'<g transform="translate({num(x)} {num(y)})">'
        f'<g class="gb" style="animation-delay:-{num(delay)}s">'
        f'<g class="gf" style="animation-duration:{num(period)}s">'
        f'<path d="{wing}" stroke="{colour}" stroke-width="1.7" stroke-linecap="round" '
        f'stroke-linejoin="round" fill="none"/></g></g></g>'
    )


def _envelope(x: float, y: float, colour: str) -> str:
    """A 12 x 9 envelope outline whose top left corner is (x, y)."""
    return (f'<g transform="translate({num(x)} {num(y)})" fill="none" stroke="{colour}" '
            f'stroke-width="1.2" stroke-linejoin="round">'
            f'<rect width="12" height="9" rx="1.5"/><path d="M.8 1 6 5 11.2 1"/></g>')


def render_banner(banner: Dict, theme) -> str:
    """banner = {name, tagline, details: [str, ...], email}."""
    b = theme.banner
    defs = (
        f'<defs>'
        f'<linearGradient id="{GRADIENT_ID}" x1="0" y1="0" x2="1" y2="0.6">'
        f'<stop offset="0" stop-color="{b.night}"/>'
        f'<stop offset="0.55" stop-color="{b.top}"/>'
        f'<stop offset="1" stop-color="{b.bottom}"/></linearGradient>'
        # The sea fades out to the right, before it reaches the text, and thins out at
        # the horizon, so the far rows dissolve rather than stop.
        f'<linearGradient id="{FADE_ID}" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0" stop-color="#fff"/><stop offset="0.45" stop-color="#fff"/>'
        f'<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
        f'<mask id="{MASK_ID}" maskUnits="userSpaceOnUse" x="0" y="0" '
        f'width="{SEA_W}" height="{HEIGHT}">'
        f'<rect width="{SEA_W}" height="{HEIGHT}" fill="url(#{FADE_ID})"/></mask>'
        f'</defs>'
    )

    rows = [_row(k, theme) for k in range(ROWS)]
    sea = f'<g mask="url(#{MASK_ID})">{"".join(r[0] for r in rows)}</g>'
    sky = _moon(b.value) + "".join(_gull(*g, b.value) for g in GULLS)

    # Right hand block: name, an outlined tagline pill, then the details and the email.
    name = banner["name"].upper()
    name_size = 36
    parts = [
        f'<text x="{RIGHT}" y="92" font-family="{esc(SANS)}" font-size="{name_size}" '
        f'font-weight="300" letter-spacing="4" text-anchor="end" fill="{b.value}">'
        f'{esc(name)}</text>'
    ]
    tagline = banner["tagline"].upper()
    pill_w = text_width(tagline, 10.5) + 1.6 * len(tagline) + 32
    parts.append(f'<rect x="{num(RIGHT - pill_w)}" y="110" width="{num(pill_w)}" height="26" '
                 f'rx="13" fill="none" stroke="{b.label}" stroke-opacity="0.8"/>')
    parts.append(text(RIGHT - pill_w / 2, 127, tagline, size=10.5, fill=b.value,
                      weight="600", spacing=1.6, anchor="middle"))
    y = 164
    for line in banner.get("details", []):
        parts.append(text(RIGHT - 4, y, line, size=11.5, fill=b.label, anchor="end"))
        y += 19
    email = banner.get("email")
    if email:
        y += 4
        parts.append(text(RIGHT - 4, y, email, size=11.5, fill=b.value, anchor="end"))
        parts.append(_envelope(RIGHT - 4 - text_width(email, 11.5) - 20, y - 9, b.value))

    style = (
        "".join(r[1] for r in rows)
        + ".gf{animation:gf 1s ease-in-out infinite}"
        "@keyframes gf{0%,100%{transform:scaleY(1)}50%{transform:scaleY(0.25)}}"
        ".gb{animation:gb 6s ease-in-out infinite}"
        "@keyframes gb{0%,100%{transform:translate(0,0)}50%{transform:translate(9px,-5px)}}"
        "@media(prefers-reduced-motion:reduce){.gf,.gb,"
        + ",".join(f".bw{k}" for k in range(ROWS))
        + "{animation:none}}"
    )

    body = (
        defs
        + f'<rect width="{WIDTH}" height="{HEIGHT}" rx="16" fill="url(#{GRADIENT_ID})"/>'
        + sky + sea + "".join(parts)
    )
    alt = f"{banner['name']}. {banner['tagline']}. " + ". ".join(banner.get("details", []))
    if email:
        alt += f". {email}"
    return document(WIDTH, HEIGHT, body, title=alt, style=style)
