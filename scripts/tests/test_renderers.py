import re
import xml.etree.ElementTree as ET

from profile_assets.banner import ROWS, render_banner
from profile_assets.contact import link_width, render_link
from profile_assets.figure import load_grid, render_figure
from profile_assets.icons import Icon
from profile_assets.stack import TILE, per_row, render_stack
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
BANNER = {
    "name": "Adithi Thoradeniya",
    "lines": ["BSc (Hons) in Computer Science", "Some Institute, Somewhere",
              "affiliated with Another University"],
}


def _text(svg):
    return "".join(ET.fromstring(svg).itertext())


def _title(svg):
    return ET.fromstring(svg).find(f"{NS}title").text


# --- stack -----------------------------------------------------------------

def test_stack_is_tiles_only_with_no_heading_or_names():
    svg = render_stack(TIERS, ICONS, LIGHT)
    # The <title>, plus the monogram drawn for the one tool without a logo: no labels.
    assert _text(svg) == _title(svg) + "DD"


def test_stack_board_is_as_wide_as_every_other_panel():
    from profile_assets.banner import WIDTH as BANNER_W
    from profile_assets.work import WIDTH as WORK_W
    assert int(ET.fromstring(render_stack(TIERS, ICONS, LIGHT)).get("width")) == BANNER_W == WORK_W


def test_stack_draws_one_tile_per_tool_and_wraps_into_rows():
    svg = render_stack(TIERS, ICONS, LIGHT)
    assert svg.count(f'width="{TILE - 1}"') == 4
    many = [{"name": "T", "tools": [{"name": str(i), "icon": "sq"} for i in range(per_row() + 1)]}]
    one_row = int(ET.fromstring(svg).get("height"))
    assert int(ET.fromstring(render_stack(many, ICONS, LIGHT)).get("height")) > one_row


def test_stack_dark_version_repaints_only_near_black_logos():
    dark_logo = {"k": Icon('<path fill="#181616" d="M0 0h24v24H0z"/>', 24.0, 24.0), **ICONS}
    tiers = [{"name": "T", "tools": [{"name": "K", "icon": "k"}, {"name": "S", "icon": "sq"}]}]
    light, dark = render_stack(tiers, dark_logo, LIGHT), render_stack(tiers, dark_logo, DARK)
    assert DARK.tile.fill in dark and LIGHT.tile.fill in light
    assert "#181616" not in dark and f'fill="{DARK.tile.ink}" d="M0 0h24v24H0z"' in dark
    assert "#ff0000" in dark                                # brand colours untouched


def test_stack_alt_text_lists_the_whole_stack():
    alt = _title(render_stack(TIERS, ICONS, LIGHT))
    assert alt == "Tech stack: A, B, C, D"


# --- banner ----------------------------------------------------------------

def test_banner_carries_only_the_name_and_degree_lines_in_garamond():
    svg = render_banner(BANNER, LIGHT)
    content = _text(svg).replace(_title(svg), "")
    assert "Adithi Thoradeniya" in content
    for line in BANNER["lines"]:
        assert line in content
    assert "@" not in content.split("}")[-1]                # no email outside the stylesheet
    assert "Garamond" in svg
    assert _title(svg).startswith("Adithi Thoradeniya. BSc (Hons)")


def test_banner_is_dark_in_the_shared_palette():
    svg = render_banner(BANNER, LIGHT)
    for colour in (LIGHT.banner.night, LIGHT.banner.top, LIGHT.banner.bottom,
                   LIGHT.banner.label, LIGHT.banner.value):
        assert colour in svg


def test_banner_waves_loop_seamlessly_and_respect_reduced_motion():
    svg = render_banner(BANNER, LIGHT)
    for k in range(ROWS):
        # Each row slides by exactly its own wavelength per loop.
        shift = float(re.search(r"@keyframes bw%d\{to\{transform:translateX\(-([\d.]+)px" % k,
                                svg).group(1))
        path = re.search(r'<g class="bw%d"><path d="([^"]+)"' % k, svg).group(1)
        xs = [float(x) for x in re.findall(r"M([\d.]+) ", path)]
        pitch = xs[1] - xs[0]
        assert abs(shift / pitch - round(shift / pitch)) < 0.02
        assert xs[-1] >= shift   # drawn at least one wavelength past the left edge
    assert "prefers-reduced-motion" in svg


def test_banner_without_lines_still_renders():
    svg = render_banner({"name": "A B"}, LIGHT)
    assert _title(ET.tostring(ET.fromstring(svg), encoding="unicode")) == "A B. "


# --- contact ---------------------------------------------------------------

SHORT = {"id": "email", "label": "Email", "value": "a@b.c"}
LONG = {"id": "portfolio", "label": "Portfolio", "value": "a-much-longer-address.example.com"}


def test_contact_link_has_no_background_and_is_sized_to_its_text():
    assert link_width(LONG) > link_width(SHORT)
    svg = render_link(SHORT, LIGHT)
    assert "<rect" not in svg.replace('<rect x="-7"', "")   # only the envelope's own outline
    assert _title(svg) == "Email: a@b.c"
    assert _text(svg) == "Email: a@b.c" + "Email" + "a@b.c"


def test_contact_link_has_light_and_dark_versions_with_the_same_words():
    light, dark = render_link(SHORT, LIGHT), render_link(SHORT, DARK)
    assert light != dark and _text(light) == _text(dark)
    assert LIGHT.link.label in light and DARK.link.label in dark


def test_contact_link_icon_follows_its_id():
    assert "<ellipse" in render_link(LONG, LIGHT)            # globe
    assert ">in<" in render_link(dict(SHORT, id="linkedin"), LIGHT)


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
    svg = render_figure(64, LIGHT.figure)
    root = ET.fromstring(svg)
    assert root.get("aria-hidden") == "true"
    assert LIGHT.figure == LIGHT.link.badge and DARK.figure == DARK.link.badge
    assert LIGHT.figure in svg
    assert int(root.get("width")) <= 72
    assert int(ET.fromstring(render_figure(192, LIGHT.figure)).get("width")) > int(root.get("width"))


def test_figure_grid_is_a_rectangle_of_dots():
    rows = load_grid()
    assert len(set(len(r) for r in rows)) == 1
    assert set("".join(rows)) == {"#", "."}
