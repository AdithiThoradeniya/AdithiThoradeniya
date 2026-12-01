"""The butterfly, drawn from scratch as two wing curves and a body.

Original geometry: a generic butterfly seen from above, not traced from any artwork.
Used by scripts/graph_butterfly.py to replace the snake in the contribution graph.
"""
from __future__ import annotations

from .svg import num

# One wing in a unit box, hinged on the body axis at x = 0 and opening to the left.
_UPPER = "M0 0C-.25-.9-1-.95-.95-.35C-.9 0-.4.05 0 0"
_LOWER = "M0 0C-.2.15-.75.25-.65.7C-.55.95-.15.6 0 0"

WING_CLASS = "bw"

# Wings hinge on x = 0, which is the default SVG transform origin, so scaling X
# squashes each wing toward the body without needing transform-box or transform-origin.
FLAP_CSS = (
    ".%s{animation:flap 460ms ease-in-out infinite}"
    "@keyframes flap{0%%,100%%{transform:scaleX(1)}50%%{transform:scaleX(0.34)}}"
    "@media(prefers-reduced-motion:reduce){.%s{animation:none}}"
) % (WING_CLASS, WING_CLASS)


def butterfly(size: float, fill: str, *, flap: bool = True) -> str:
    """A butterfly `size` px across, centred on (0, 0), wings open to both sides.

    With `flap`, each wing carries WING_CLASS so FLAP_CSS animates it.
    """
    s = size / 2
    cls = f' class="{WING_CLASS}"' if flap else ""
    wing = f'<path d="{_UPPER}{_LOWER}" fill="{fill}"/>'
    return (
        f'<g transform="scale({num(s)})">'
        f"<g{cls}>{wing}</g>"
        f'<g transform="scale(-1 1)"><g{cls}>{wing}</g></g>'
        f'<rect x="-0.05" y="-0.34" width="0.1" height="0.74" rx="0.05" fill="{fill}"/>'
        f"</g>"
    )


def mote(r: float, fill: str, opacity: float) -> str:
    """One dot of the trail left behind the butterfly, centred on (0, 0)."""
    return f'<circle r="{num(r)}" fill="{fill}" fill-opacity="{num(opacity)}"/>'
