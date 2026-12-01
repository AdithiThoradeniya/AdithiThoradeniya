import re
import xml.etree.ElementTree as ET

from profile_assets.box import render_box
from profile_assets.cases import render_header, render_row
from profile_assets.hero import render_hero
from profile_assets.icons import Icon
from profile_assets.motifs import butterfly, stars, yoyo
from profile_assets.purify import render_purify
from profile_assets.theme import PARIS_NIGHT as T
from profile_assets.tickets import render_ticket

SQUARE = Icon("M0 0h24v24H0z", 24.0)
ICONS = {"sq": SQUARE}
NS = "{http://www.w3.org/2000/svg}"


def _all_text(svg):
    return "".join(ET.fromstring(svg).itertext())


def _title(svg):
    return ET.fromstring(svg).find(f"{NS}title").text


def _wrap(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg">{body}</svg>'


def test_motifs_are_well_formed_and_stars_deterministic():
    ET.fromstring(_wrap(butterfly(10, 10, 20, T.akuma, cls="flap")))
    assert 'class="flap"' in butterfly(10, 10, 20, T.akuma, cls="flap")
    spin = yoyo(50, 50, 20, T, cls="spin")
    ET.fromstring(_wrap(spin))
    assert T.accent in spin and T.spot in spin
    assert stars(0, 0, 100, 50, 12, 7, T) == stars(0, 0, 100, 50, 12, 7, T)
    assert stars(0, 0, 100, 50, 12, 7, T) != stars(0, 0, 100, 50, 12, 8, T)


HERO_CARD = {
    "title": "Adithi Thoradeniya",
    "role": "Software engineer · full-stack bug purifier",
    "caption": '"Bye bye, little bugs!"',
    "horizon": [{"name": f"Tool{i}", "icon": "sq"} for i in range(7)] + [{"name": "Mono", "mono": "MO"}],
}


def test_hero_has_bugs_yoyo_logos_skyline_and_title():
    svg = render_hero(HERO_CARD, ICONS, T)
    content = _all_text(svg)
    assert "ADITHI THORADENIYA" in content and "little bugs" in content
    assert svg.count('class="rise"') == 8
    assert ">MO<" in svg
    assert T.akuma in svg and T.accent in svg and T.gold in svg
    assert 'id="tower"' in svg and 'id="skyline"' in svg
    assert "prefers-reduced-motion" in svg


def test_box_labels_every_tier_and_places_every_tool():
    tiers = [
        {"name": "Languages", "tools": [{"name": "A", "icon": "sq"}]},
        {"name": "Frameworks & data", "tools": [{"name": "B", "icon": "sq"}, {"name": "C", "mono": "C"}]},
        {"name": "Tools & ops", "tools": [{"name": "D", "icon": "sq"}]},
    ]
    svg = render_box(tiers, ICONS, T)
    content = _all_text(svg)
    for label in ("LANGUAGES", "FRAMEWORKS & DATA", "TOOLS & OPS", "4 TOOLS"):
        assert label in content
    assert all(n in content for n in "ABCD")
    assert svg.count("<polygon") >= 3


def test_purify_strip_shows_dark_and_white_butterflies():
    svg = render_purify(T)
    ET.fromstring(svg)
    assert T.akuma in svg and T.ink in svg and T.accent in svg
    assert "prefers-reduced-motion" in svg


def test_case_rows():
    header = render_header("Akuma case files", "Adithi Thoradeniya · 4 cases", T)
    assert "AKUMA CASE FILES" in _all_text(header)
    done = render_row({"number": 3, "title": "FontDetective", "stack": "Chrome · CDP", "status": "purified"}, T)
    open_ = render_row({"number": 4, "title": "TRACE", "stack": "Python · PyTorch", "status": "in progress"}, T)
    assert "Case 03" in _all_text(done) and "PURIFIED" in _all_text(done)
    assert "IN PROGRESS" in _all_text(open_)
    assert T.akuma in open_ and T.akuma not in done
    assert _title(open_) == "Case 04: TRACE (in progress)"


def test_ticket_calls_a_hero():
    svg = render_ticket({"id": "email", "title": "Email", "detail": "send a yo-yo call"}, T)
    content = _all_text(svg)
    assert "CALL A HERO" in content and "Email" in content and "send a yo-yo call" in content
    assert "MEET AT" in content and "EIFFEL" in content
    assert T.spot in svg
    assert _title(svg) == "Call a hero: Email, send a yo-yo call"
