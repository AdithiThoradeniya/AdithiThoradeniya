import re
import xml.etree.ElementTree as ET

from profile_assets.bio import render_bio
from profile_assets.contact import common_width, pill_width, render_pill
from profile_assets.figure import load_grid, render_figure
from profile_assets.icons import Icon
from profile_assets.stack import FIRST_R, LOGO, _centre_y, render_stack
from profile_assets.theme import DARK, LIGHT
from profile_assets.work import render_row

ICONS = {"sq": Icon('<path fill="#ff0000" d="M0 0h24v24H0z"/>', 24.0, 24.0)}
NS = "{http://www.w3.org/2000/svg}"

TIERS = [
    {"name": "Languages", "tools": [{"name": "A", "icon": "sq"}, {"name": "B", "icon": "sq"}]},
    {"name": "Frameworks & data", "tools": [{"name": "C", "icon": "sq"}]},
    {"name": "Tools & ops", "tools": [{"name": "D", "mono": "DD"}]},
]
ROW = {
    "title": "FontDetective",
    "blurb": "A Chrome extension that traces fonts.",
    "stack": "JavaScript · CDP",
    "status": "shipped",
}
POINTS = [
    {"label": "Name", "value": "Adithi Thoradeniya"},
    {"label": "Based in", "value": "Somewhere"},
    {"label": "Focus", "value": "Full stack"},
]


def _text(svg):
    return "".join(ET.fromstring(svg).itertext())


def _title(svg):
    return ET.fromstring(svg).find(f"{NS}title").text


# --- stack -----------------------------------------------------------------

def test_stack_draws_one_bare_circle_per_tier():
    svg = render_stack(TIERS, ICONS, LIGHT)
    ET.fromstring(svg)
    cy = _centre_y(len(TIERS))
    assert svg.count(f'<circle cx="430" cy="{cy:g}"') == 3   # three walls, all concentric
    assert "stroke-dasharray" not in svg                     # no ticks, no crenellations


def test_stack_sits_on_a_board_but_nothing_sits_behind_each_logo():
    """One board for the whole graphic, no chip under any single logo."""
    svg = render_stack(TIERS, ICONS, LIGHT)
    assert svg.count("<rect") == 1                           # the board, and only that
    assert LIGHT.board in svg and LIGHT.board_edge in svg
    assert svg.count("#ff0000") == 3                         # the three vendored logos
    assert ">DD<" in svg                                     # and one monogram


def test_stack_board_carries_no_heading_of_its_own():
    """The README owns the heading, so the anchor it generates keeps working."""
    content = _text(render_stack(TIERS, ICONS, LIGHT))
    assert "TECH STACK" not in content and "TOOLS" not in content.replace("TOOLS & OPS", "")


def test_stack_board_is_as_wide_as_every_other_panel():
    from profile_assets.bio import WIDTH as BIO_W
    from profile_assets.work import WIDTH as WORK_W
    assert int(ET.fromstring(render_stack(TIERS, ICONS, LIGHT)).get("width")) == BIO_W == WORK_W


def test_stack_places_every_logo_inside_its_wall():
    tier = [{"name": "Languages", "tools": [{"name": "A", "icon": "sq"}]}]
    svg = render_stack(tier, ICONS, LIGHT)
    cy = _centre_y(1)
    x, y = (float(v) for v in re.search(r"translate\(([-\d.]+) ([-\d.]+)\)", svg).groups())
    centre_y = y + LOGO / 2          # translate is the logo's top left corner
    assert centre_y > cy - FIRST_R   # below the top of the circle, so inside it
    assert abs(centre_y - (cy - FIRST_R)) > 10


def test_stack_names_every_tool_and_tier_in_plain_words():
    content = _text(render_stack(TIERS, ICONS, LIGHT))
    for name in ("A", "B", "C", "D", "LANGUAGES", "FRAMEWORKS & DATA", "TOOLS & OPS"):
        assert name in content


def test_stack_grows_with_the_number_of_tiers():
    one = int(ET.fromstring(render_stack(TIERS[:1], ICONS, LIGHT)).get("height"))
    three = int(ET.fromstring(render_stack(TIERS, ICONS, LIGHT)).get("height"))
    assert three > one


def test_stack_alt_text_lists_the_whole_stack():
    alt = _title(render_stack(TIERS, ICONS, LIGHT))
    assert alt.startswith("Stack:") and "Languages: A, B" in alt


# --- bio -------------------------------------------------------------------

def test_bio_is_a_dark_banner_of_points():
    svg = render_bio(POINTS, LIGHT)
    ET.fromstring(svg)
    for colour in (LIGHT.banner.top, LIGHT.banner.bottom, LIGHT.banner.label,
                   LIGHT.banner.value):
        assert colour in svg
    assert "<linearGradient" in svg
    content = _text(svg)
    for point in POINTS:
        assert point["label"].upper() in content and point["value"] in content


def test_bio_has_one_bullet_per_point_and_nothing_else_behind_the_text():
    svg = render_bio(POINTS, LIGHT)
    bullet = f'r="3.2" fill="{LIGHT.banner.bullet}"'
    assert svg.count(bullet) == len(POINTS)
    assert svg.count("<circle") == len(POINTS)   # the bullets are the only circles
    assert "<path" not in svg                    # no network, no texture


def test_bio_grows_a_row_at_a_time_in_two_columns():
    two = int(ET.fromstring(render_bio(POINTS[:2], LIGHT)).get("height"))
    six = int(ET.fromstring(render_bio(POINTS * 2, LIGHT)).get("height"))
    assert six > two


# --- contact ---------------------------------------------------------------

SHORT = {"id": "a", "label": "Email", "value": "a@b.c"}
LONG = {"id": "b", "label": "Email", "value": "a-much-longer-address@example.com"}


def test_contact_pill_is_oval_and_sized_to_its_text():
    assert pill_width(LONG) > pill_width(SHORT)
    svg = render_pill(SHORT, LIGHT)
    root = ET.fromstring(svg)
    assert int(root.get("height")) == 44
    assert 'rx="21.25"' in svg                              # fully rounded ends
    assert _title(svg) == "Email: a@b.c"


def test_contact_pills_share_one_width_so_they_line_up():
    wide = common_width([SHORT, LONG])
    assert wide == pill_width(LONG)
    for item in (SHORT, LONG):
        assert int(ET.fromstring(render_pill(item, LIGHT, wide)).get("width")) == wide


def test_contact_pills_are_sage_with_readable_text():
    svg = render_pill(SHORT, LIGHT)
    assert LIGHT.pill.fill == "#455F5B"
    assert LIGHT.pill.fill in svg and LIGHT.pill.line in svg
    assert LIGHT.pill.label in svg and LIGHT.pill.value in svg


# --- work ------------------------------------------------------------------

def test_work_row_shows_title_blurb_stack_and_status():
    content = _text(render_row(ROW, LIGHT))
    assert "FontDetective" in content
    assert "A Chrome extension that traces fonts." in content
    assert "JAVASCRIPT · CDP" in content and "SHIPPED" in content


def test_work_row_has_a_different_light_and_dark_version():
    light, dark = render_row(ROW, LIGHT), render_row(ROW, DARK)
    assert light != dark
    assert LIGHT.panel in light and DARK.panel in dark
    assert _text(light) == _text(dark)                      # same words, different paint


def test_work_row_marks_open_work_differently():
    open_row = dict(ROW, status="in progress")
    assert LIGHT.rings[0] in render_row(open_row, LIGHT)
    assert LIGHT.accent in render_row(ROW, LIGHT)
    assert "IN PROGRESS" in _text(render_row(open_row, LIGHT))


def test_work_row_has_no_rotated_stamp():
    assert "rotate(" not in render_row(ROW, LIGHT)


def test_work_row_alt_text_reads_as_a_sentence():
    assert _title(render_row(ROW, LIGHT)).startswith("FontDetective (shipped): A Chrome extension")


# --- figure ----------------------------------------------------------------

def test_figure_is_decorative_and_scales():
    svg = render_figure(96, LIGHT.muted)
    root = ET.fromstring(svg)
    assert root.get("aria-hidden") == "true"
    assert LIGHT.muted in svg
    assert int(root.get("width")) <= 110
    assert int(ET.fromstring(render_figure(192, LIGHT.muted)).get("width")) > int(root.get("width"))


def test_figure_grid_is_a_rectangle_of_dots():
    rows = load_grid()
    assert len(set(len(r) for r in rows)) == 1
    assert set("".join(rows)) == {"#", "."}
