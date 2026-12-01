from profile_assets.icons import Icon, draw_logo, load_icon_paths

COLOUR = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128"><path fill="#3776AB" d="M0 0h9"/><path fill="#FFD43B" d="M2 2h3"/></svg>'
MONO = '<svg viewBox="0 0 24 24"><path fill="currentColor" d="M0 0h1"/></svg>'


def test_load_keeps_the_whole_body_and_its_colours(tmp_path):
    (tmp_path / "python.svg").write_text(COLOUR)
    icon = load_icon_paths(tmp_path)["python"]
    assert icon.w == 128.0 and icon.h == 128.0
    assert "#3776AB" in icon.body and "#FFD43B" in icon.body
    assert "<svg" not in icon.body


def test_load_defaults_the_viewbox(tmp_path):
    (tmp_path / "m.svg").write_text('<svg><path d="M0 0h1"/></svg>')
    assert load_icon_paths(tmp_path)["m"] == Icon('<path d="M0 0h1"/>', 24.0, 24.0)


def test_load_skips_an_empty_file(tmp_path):
    (tmp_path / "empty.svg").write_text('<svg viewBox="0 0 24 24"></svg>')
    assert load_icon_paths(tmp_path) == {}


def test_draw_logo_fits_the_box_and_supplies_a_colour_for_currentcolor(tmp_path):
    (tmp_path / "database.svg").write_text(MONO)
    icon = load_icon_paths(tmp_path)["database"]
    out = draw_logo(icon, "DB", 50, 50, 24, "#17395c")
    assert "scale(1)" in out and 'color="#17395c"' in out
    assert "currentColor" in out


def test_draw_logo_falls_back_to_a_monogram():
    mono = draw_logo(None, "XG", 10, 10, 24, "#17395c")
    assert "<circle" in mono and ">XG<" in mono


STAMPED = (
    '<svg xmlns="http://www.w3.org/2000/svg" xmlns:c2pa="http://c2pa.org/" viewBox="0 0 24 24">'
    '<path fill="#f00" d="M0 0h1"/><metadata><c2pa:manifest>AAAA</c2pa:manifest></metadata></svg>'
)


def test_load_drops_provenance_metadata(tmp_path):
    """Its namespace is declared on the <svg> we strip, so keeping it would break the XML."""
    (tmp_path / "s.svg").write_text(STAMPED)
    body = load_icon_paths(tmp_path)["s"].body
    assert "c2pa" not in body and "<metadata" not in body
    assert '#f00' in body
