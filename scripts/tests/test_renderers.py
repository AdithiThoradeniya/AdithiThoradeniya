import re
import xml.etree.ElementTree as ET

import numpy as np

from profile_assets.breach import render_breach
from profile_assets.expeditions import render_header, render_row
from profile_assets.hero import render_hero
from profile_assets.icons import Icon
from profile_assets.theme import SURVEY_CORPS as T
from profile_assets.tickets import render_ticket
from profile_assets.walls import render_walls

SQUARE = Icon("M0 0h24v24H0z", 24.0)
ICONS = {"sq": SQUARE}
NS = "{http://www.w3.org/2000/svg}"


def _parse(svg):
    return ET.fromstring(svg)


def _all_text(svg):
    return "".join(_parse(svg).itertext())


def _title(svg):
    return _parse(svg).find(f"{NS}title").text


HERO_CARD = {
    "title": "Adithi Thoradeniya",
    "role": "Software engineer · Scout Regiment",
    "caption": '"Beyond the stack are... more frameworks."',
    "horizon": [{"name": f"Tool{i}", "icon": "sq"} for i in range(7)] + [{"name": "Mono", "mono": "MO"}],
}


def _hero(tip=(5, 10)):
    grid = np.zeros((16, 12), dtype=bool)  # 4 braille rows x 6 cols
    grid[0, 0] = True
    return render_hero(HERO_CARD, grid, tip, ICONS, T)


def test_hero_draws_dots_logos_horizon_and_title():
    svg = _hero()
    content = _all_text(svg)
    assert "ADITHI THORADENIYA" in content and "more frameworks" in content
    assert 'stroke-linecap="round"' in svg
    assert svg.count('class="rise"') == 8          # every horizon logo rises
    assert ">MO<" in svg                            # monogram fallback
    assert "prefers-reduced-motion" in svg
    assert T.bg in svg and T.ink in svg


def test_hero_horizon_starts_at_the_fingertip():
    near, far = _hero(tip=(1, 4)), _hero(tip=(11, 4))
    x_near = float(re.search(r'id="horizon" d="M([\d.]+)', near).group(1))
    x_far = float(re.search(r'id="horizon" d="M([\d.]+)', far).group(1))
    assert x_far > x_near


def test_walls_label_every_wall_and_escape_names():
    walls = [
        {"name": "Wall Sina", "holds": "Languages", "tools": [{"name": "A", "icon": "sq"}]},
        {"name": "Wall Rose", "holds": "Frameworks & data", "tools": [{"name": "B", "icon": "sq"}, {"name": "C", "mono": "C"}]},
        {"name": "Wall Maria", "holds": "Tools & ops", "tools": [{"name": "D", "icon": "sq"}]},
    ]
    svg = render_walls(walls, ICONS, T)
    _parse(svg)  # '&' must be escaped
    content = _all_text(svg)
    for label in ("WALL SINA · LANGUAGES", "WALL ROSE · FRAMEWORKS & DATA", "WALL MARIA · TOOLS & OPS"):
        assert label in content
    assert all(n in content for n in "ABCD")
    assert svg.count("<textPath") == 3


def test_breach_blinks_and_can_be_stilled():
    svg = render_breach(T)
    _parse(svg)
    assert 'class="eye"' in svg and "@keyframes blink" in svg
    assert "prefers-reduced-motion" in svg


def test_expedition_header_and_rows():
    header = render_header("Expeditions outside the walls", "Adithi Thoradeniya · 4 expeditions", T)
    assert "EXPEDITIONS OUTSIDE THE WALLS" in _all_text(header)
    returned = render_row({"number": 56, "title": "FontDetective", "stack": "Chrome · CDP", "status": "returned"}, T)
    classified = render_row({"number": 57, "title": "TRACE", "stack": "Python · PyTorch", "status": "classified"}, T)
    assert "No.56" in _all_text(returned) and "RETURNED" in _all_text(returned)
    assert "CLASSIFIED" in _all_text(classified)
    assert "stroke-dasharray" in classified and "stroke-dasharray" not in returned
    assert _title(classified) == "Expedition No.57: TRACE (classified)"


def test_ticket_is_an_enlistment_slip():
    svg = render_ticket({"id": "email", "title": "Email", "detail": "send a raven"}, T)
    content = _all_text(svg)
    assert "ENLIST" in content and "Email" in content and "send a raven" in content
    assert "REPORT TO" in content and "TROST" in content
    assert _title(svg) == "Enlist: Email, send a raven"
