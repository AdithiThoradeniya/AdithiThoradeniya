from profile_assets.icons import Icon, draw_player, load_icon_paths
from profile_assets.theme import SURVEY_CORPS


def test_load_reads_viewbox_and_joins_all_paths(tmp_path):
    (tmp_path / "a.svg").write_text('<svg viewBox="0 0 24 24"><path d="M0 0h1"/><path d="M2 2h1"/></svg>')
    (tmp_path / "b.svg").write_text('<svg viewBox="0 0 128 128"><path fill="x" d="M0 0h9"/></svg>')
    icons = load_icon_paths(tmp_path)
    assert icons["a"] == Icon("M0 0h1M2 2h1", 24.0)
    assert icons["b"] == Icon("M0 0h9", 128.0)


def test_draw_player_scales_by_viewbox_and_falls_back_to_monogram():
    big = draw_player(Icon("M0 0h9", 128.0), "PW", 50, 50, 32, SURVEY_CORPS)
    assert "scale(0.25)" in big and SURVEY_CORPS.ink in big
    mono = draw_player(None, "XG", 10, 10, 24, SURVEY_CORPS)
    assert "<circle" in mono and ">XG<" in mono
