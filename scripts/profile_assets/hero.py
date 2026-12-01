"""'Purified stack': dark bugs fly in, pass a spotted yo-yo and come out as her stack, over Paris at night."""
from __future__ import annotations

from typing import Dict, List

from .icons import Icon, draw_player
from .motifs import _lcg, butterfly, stars, yoyo
from .svg import document, num, text

WIDTH, HEIGHT = 860, 400
BAND = 190          # y of the flight path
YOYO_X = 250
LOGO = 32
TOWER_X = 690
GROUND = HEIGHT
TOWER_TOP = BAND + 50    # spire tip stays below the logo labels

STYLE = (
    ".flap{transform-box:fill-box;transform-origin:center;animation:flap .45s ease-in-out infinite alternate}"
    ".spin{transform-box:fill-box;transform-origin:center;animation:spin 2.4s linear infinite}"
    ".rise{opacity:0;animation:rise .7s ease-out forwards}"
    ".tw{animation:tw 3s ease-in-out infinite}"
    "@keyframes flap{to{transform:scaleX(.35)}}"
    "@keyframes spin{to{transform:rotate(360deg)}}"
    "@keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}"
    "@keyframes tw{50%{opacity:.2}}"
    "@media (prefers-reduced-motion:reduce){.flap,.spin,.tw{animation:none}.rise{animation:none;opacity:1}}"
)


def _tower_half_width(y: float) -> float:
    """Half width of the tower at height y: a concave flare from the tip down to the feet."""
    t = (y - TOWER_TOP) / (GROUND - TOWER_TOP)
    return 4 + 52 * t * t


def _tower(theme) -> str:
    cx = TOWER_X
    ys = list(range(TOWER_TOP, GROUND + 1, 5))
    span = GROUND - TOWER_TOP
    levels = [TOWER_TOP] + [round(TOWER_TOP + f * span) for f in (.225, .45, .775)]
    left = "".join(f"{'M' if i == 0 else 'L'}{num(cx - _tower_half_width(y))} {y}" for i, y in enumerate(ys))
    right = "".join(f"{'M' if i == 0 else 'L'}{num(cx + _tower_half_width(y))} {y}" for i, y in enumerate(ys))
    parts = [f"M{cx} {TOWER_TOP}L{cx} {TOWER_TOP - 16}", left, right]
    for y in levels[1:]:                            # platforms
        w = _tower_half_width(y) + 6
        parts.append(f"M{num(cx - w)} {y}L{num(cx + w)} {y}")
    w = _tower_half_width(GROUND)                   # arch between the feet
    parts.append(f"M{num(cx - w + 16)} {GROUND}Q{cx} {num(TOWER_TOP + .79 * span)} {num(cx + w - 16)} {GROUND}")
    lattice = []
    for top, bottom in zip(levels, levels[1:]):     # crossed braces between the levels
        steps = 2 if bottom - top < 50 else 3
        for k in range(steps):
            y1 = top + (bottom - top) * k / steps
            y2 = top + (bottom - top) * (k + 1) / steps
            w1, w2 = _tower_half_width(y1), _tower_half_width(y2)
            lattice.append(f"M{num(cx - w1)} {num(y1)}L{num(cx + w2)} {num(y2)}")
            lattice.append(f"M{num(cx + w1)} {num(y1)}L{num(cx - w2)} {num(y2)}")
    return (
        f'<g id="tower"><path d="{"".join(parts)}" stroke="{theme.gold}" stroke-opacity=".85" stroke-width="2" '
        f'stroke-linecap="round" fill="none"/>'
        f'<path d="{"".join(lattice)}" stroke="{theme.gold}" stroke-opacity=".45" stroke-width="1.2" '
        f'stroke-dasharray="2 3" fill="none"/></g>'
    )


def _skyline(theme) -> str:
    """Deterministic row of mansard-roofed buildings with a few lit windows."""
    rnd = _lcg(1789)
    bodies: List[str] = []
    windows: List[str] = []
    x = -6.0
    while x < WIDTH:
        w = 34 + next(rnd) * 40
        h = 38 + next(rnd) * 52
        if abs((x + w / 2) - TOWER_X) < 70:
            h = min(h, 44)           # keep the tower's legs visible
        top = GROUND - h
        roof = 8 + next(rnd) * 6
        bodies.append(f"M{num(x)} {GROUND}L{num(x)} {num(top + roof)}L{num(x + 5)} {num(top)}"
                      f"L{num(x + w - 5)} {num(top)}L{num(x + w)} {num(top + roof)}L{num(x + w)} {GROUND}Z")
        if next(rnd) > 0.5:          # a chimney
            cx = x + 8 + next(rnd) * (w - 20)
            bodies.append(f"M{num(cx)} {num(top)}h5v-7h-5Z")
        wy = top + roof + 6
        while wy < GROUND - 8:
            wx = x + 6
            while wx < x + w - 8:
                if next(rnd) > 0.72:
                    windows.append(f"M{num(wx)} {num(wy)}h3v4h-3Z")
                wx += 9
            wy += 11
        x += w + 2
    return (f'<g id="skyline"><path d="{"".join(bodies)}" fill="{theme.surface}"/>'
            f'<path d="{"".join(windows)}" fill="{theme.gold}" fill-opacity=".8"/></g>')


def render_hero(card: Dict, icons: Dict[str, Icon], theme) -> str:
    """card = {title, role, caption, horizon: [{name, icon|mono}]}."""
    parts: List[str] = [
        f'<rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="14" fill="{theme.bg}" '
        f'stroke="{theme.accent}" stroke-opacity=".7"/>',
        f'<clipPath id="card"><rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="14"/></clipPath>',
        '<g clip-path="url(#card)">',
        stars(16, 14, 470, 150, 34, 7, theme),
        stars(470, 136, 850, 160, 6, 11, theme),
        stars(16, BAND + 40, 600, GROUND - 70, 12, 23, theme),
        _tower(theme),
        _skyline(theme),
        f'<line x1="24" y1="{BAND + 12}" x2="{WIDTH - 24}" y2="{BAND + 12}" stroke="{theme.muted}" '
        f'stroke-opacity=".6" stroke-width="1.6" stroke-dasharray="1 6" stroke-linecap="round"/>',
    ]

    # the bugs, flapping in from the left
    for i, (x, y, size) in enumerate(((58, BAND - 8, 30), (118, BAND + 14, 24), (178, BAND - 14, 34))):
        parts.append(butterfly(x, y, size, theme.akuma, cls="flap", style=f"animation-delay:{num(i * 0.15)}s"))

    # the yo-yo on its string, inside a white sparkle ring
    parts.append(f'<path d="M{YOYO_X - 30} 0Q{YOYO_X - 12} {BAND - 90} {YOYO_X} {BAND - 22}" stroke="{theme.ink}" '
                 f'stroke-opacity=".7" stroke-width="1.4" stroke-dasharray="2 4" fill="none"/>')
    parts.append(f'<circle cx="{YOYO_X}" cy="{BAND}" r="34" fill="none" stroke="{theme.ink}" stroke-opacity=".5" '
                 f'stroke-width="2" stroke-dasharray="1 7" stroke-linecap="round"/>')
    parts.append(yoyo(YOYO_X, BAND, 22, theme, cls="spin"))

    # purified: white butterflies, then the stack rising one by one
    for i, (x, y, size) in enumerate(((304, BAND - 20, 20), (334, BAND + 4, 16))):
        parts.append(butterfly(x, y, size, theme.ink, cls="flap", style=f"animation-delay:{num(0.2 + i * 0.1)}s"))
    tools = card["horizon"]
    first, last = 378 + LOGO / 2, WIDTH - 30 - LOGO / 2
    step = (last - first) / max(len(tools) - 1, 1)
    for i, tool in enumerate(tools):
        cx = first + i * step
        parts.append(draw_player(icons.get(tool.get("icon", "")), tool.get("mono", tool["name"][:2]),
                                 cx, BAND - LOGO / 2 + 2, LOGO, theme, cls="rise",
                                 style=f"animation-delay:{num(0.4 + i * 0.25)}s"))
        parts.append(text(cx, BAND + 28, tool["name"], size=8, fill=theme.muted, anchor="middle"))
    parts.append("</g>")

    # title block, top right
    right = WIDTH - 36
    parts.append(text(right, 58, card["title"].upper(), size=30, fill=theme.ink, weight="800", anchor="end", spacing=2))
    parts.append(text(right, 84, card["role"], size=13, fill=theme.accent, anchor="end", weight="700"))
    parts.append(text(right, 110, card["caption"], size=15, fill=theme.text, anchor="end", italic=True))

    names = ", ".join(t["name"] for t in tools)
    alt = (f"{card['title']}: dark bugs fly past a spotted yo-yo over Paris at night and come out as {names}. "
           f"{card['caption']}")
    return document(WIDTH, HEIGHT, "".join(parts), title=alt, style=STYLE)
