"""Load vendored logo SVGs and place one: the real mark if vendored, otherwise a monogram.

The vendored files carry their own colours, so a logo is embedded whole rather than
recoloured. Ids inside each file were namespaced when it was vendored, so several logos
can sit in one document without their gradients colliding. A file drawn in `currentColor`
(the generic database mark) picks up the fallback colour instead. Any <metadata> block is
dropped, since its namespace declarations live on the <svg> element that is stripped away.
"""
from __future__ import annotations

import re
from pathlib import Path
from typing import Dict, NamedTuple, Optional

from .svg import esc, num

_VIEWBOX_RE = re.compile(r'viewBox="0 0 ([\d.]+) ([\d.]+)"')
# Some tools stamp provenance metadata into an SVG. Its namespace prefixes are declared on
# the <svg> element we drop, so carrying it into another document would break the XML.
_METADATA_RE = re.compile(r"<metadata\b.*?</metadata>", re.S)
_OPEN_RE = re.compile(r"<svg[^>]*>", re.S)
_CLOSE_RE = re.compile(r"</svg>\s*$", re.S)


class Icon(NamedTuple):
    body: str     # everything inside the file's <svg> element, colours intact
    w: float      # viewBox width
    h: float      # viewBox height


def load_icon_paths(icon_dir: Path) -> Dict[str, Icon]:
    """Map slug -> Icon for every <slug>.svg in icon_dir."""
    out: Dict[str, Icon] = {}
    for f in sorted(icon_dir.glob("*.svg")):
        src = f.read_text(encoding="utf-8").strip()
        box = _VIEWBOX_RE.search(src)
        body = _CLOSE_RE.sub("", _OPEN_RE.sub("", src, count=1))
        body = _METADATA_RE.sub("", body).strip()
        if body:
            w, h = (float(box.group(1)), float(box.group(2))) if box else (24.0, 24.0)
            out[f.stem] = Icon(body, w, h)
    return out


def draw_logo(icon: Optional[Icon], mono: str, cx: float, cy: float, size: float, fallback: str,
              cls: str = "", style: str = "") -> str:
    """Logo (or monogram) centred on (cx, cy), fitted into a size px square."""
    extra = (f' class="{cls}"' if cls else "") + (f' style="{style}"' if style else "")
    if icon:
        scale = size / max(icon.w, icon.h)
        x = cx - icon.w * scale / 2
        y = cy - icon.h * scale / 2
        return (f'<g{extra} color="{fallback}" transform="translate({num(x)} {num(y)}) '
                f'scale({num(scale)})">{icon.body}</g>')
    r = size / 2
    return (
        f'<g{extra}><circle cx="{num(cx)}" cy="{num(cy)}" r="{num(r - 1)}" fill="none" '
        f'stroke="{fallback}" stroke-width="2"/>'
        f'<text x="{num(cx)}" y="{num(cy + size * 0.16)}" font-size="{num(size * 0.42)}" '
        f'font-weight="700" text-anchor="middle" fill="{fallback}">{esc(mono)}</text></g>'
    )
