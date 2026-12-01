"""Small original motifs shared by the cards: butterflies, a spotted yo-yo, stars."""
from __future__ import annotations

from typing import List

from .svg import num

# Butterfly wings in a unit box centred on (0, 0); scaled by size/2.
_UPPER = "M0 0C-.25-.9-1-.95-.95-.35C-.9 0-.4.05 0 0"
_LOWER = "M0 0C-.2.15-.75.25-.65.7C-.55.95-.15.6 0 0"


def butterfly(cx: float, cy: float, size: float, fill: str, cls: str = "", style: str = "") -> str:
    """A simple butterfly seen from above, size px wide, centred on (cx, cy)."""
    s = size / 2
    attrs = (f' class="{cls}"' if cls else "") + (f' style="{style}"' if style else "")
    wings = (
        f'<path d="{_UPPER}{_LOWER}" fill="{fill}"/>'
        f'<path d="{_UPPER}{_LOWER}" fill="{fill}" transform="scale(-1 1)"/>'
        f'<rect x="-.05" y="-.35" width=".1" height=".75" rx=".05" fill="{fill}"/>'
    )
    return (f'<g transform="translate({num(cx)} {num(cy)})"><g{attrs}>'
            f'<g transform="scale({num(s)})">{wings}</g></g></g>')


def yoyo(cx: float, cy: float, r: float, theme, cls: str = "") -> str:
    """A red yo-yo with a centre seam and black spots."""
    attrs = f' class="{cls}"' if cls else ""
    spots = ((-.45, -.4, .2), (.45, -.4, .2), (-.5, .3, .17), (.5, .3, .17), (0, .62, .13))
    parts = [f'<circle r="{num(r)}" fill="{theme.accent}"/>',
             f'<line x1="0" y1="{num(-r)}" x2="0" y2="{num(r)}" stroke="{theme.spot}" stroke-width="{num(r * .08)}"/>']
    for x, y, sr in spots:
        parts.append(f'<circle cx="{num(x * r)}" cy="{num(y * r)}" r="{num(sr * r)}" fill="{theme.spot}"/>')
    parts.append(f'<circle r="{num(r)}" fill="none" stroke="{theme.spot}" stroke-width="{num(r * .06)}"/>')
    return f'<g transform="translate({num(cx)} {num(cy)})"><g{attrs}>{"".join(parts)}</g></g>'


def _lcg(seed: int):
    state = seed & 0x7FFFFFFF
    while True:
        state = (1103515245 * state + 12345) & 0x7FFFFFFF
        yield state / 0x7FFFFFFF


def stars(x0: float, y0: float, x1: float, y1: float, count: int, seed: int, theme) -> str:
    """Deterministic scattered stars; every third one twinkles."""
    rnd = _lcg(seed)
    out: List[str] = []
    for i in range(count):
        x, y = x0 + next(rnd) * (x1 - x0), y0 + next(rnd) * (y1 - y0)
        r = 0.6 + next(rnd) * 1.1
        cls = ' class="tw" style="animation-delay:{}s"'.format(num(i * 0.37 % 3)) if i % 3 == 0 else ""
        out.append(f'<circle{cls} cx="{num(x)}" cy="{num(y)}" r="{num(r)}" fill="{theme.gold}" '
                   f'fill-opacity="{num(0.35 + next(rnd) * 0.5)}"/>')
    return "".join(out)
