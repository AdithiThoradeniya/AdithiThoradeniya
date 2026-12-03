import shutil
from pathlib import Path

import yaml

from build import build

REPO = Path(__file__).resolve().parents[2]
EXPECTED = (
    ["banner", "stack", "stack-dark", "figure", "figure-dark"]
    + [f"work-{n}" for n in range(1, 5)]
    + [f"work-{n}-dark" for n in range(1, 5)]
    + [f"contact-{c}{v}" for c in ("email", "linkedin", "portfolio") for v in ("", "-dark")]
)


def _profile():
    return yaml.safe_load((REPO / "profile.yml").read_text(encoding="utf-8"))


def _fixture_repo(tmp_path):
    shutil.copy(REPO / "profile.yml", tmp_path / "profile.yml")
    shutil.copytree(REPO / "assets" / "icons", tmp_path / "assets" / "icons")
    return tmp_path


def test_build_writes_every_asset_once(tmp_path):
    names = sorted(p.name for p in build(_fixture_repo(tmp_path)))
    assert names == sorted(f"{stem}.svg" for stem in EXPECTED)


def test_build_is_deterministic(tmp_path):
    root = _fixture_repo(tmp_path)
    first = {p.name: p.read_bytes() for p in build(root)}
    second = {p.name: p.read_bytes() for p in build(root)}
    assert first == second


def test_committed_assets_match_a_fresh_build(tmp_path):
    """assets/ must not drift from profile.yml."""
    for built in build(_fixture_repo(tmp_path)):
        assert (REPO / "assets" / built.name).read_bytes() == built.read_bytes(), built.name


def test_each_project_row_has_a_dark_twin(tmp_path):
    names = {p.name for p in build(_fixture_repo(tmp_path))}
    for n in range(1, 5):
        assert f"work-{n}.svg" in names and f"work-{n}-dark.svg" in names


def test_every_icon_slug_in_profile_is_vendored():
    for tier in _profile()["stack"]:
        for t in tier["tools"]:
            assert ("icon" in t) != ("mono" in t), t
            if "icon" in t:
                assert (REPO / "assets" / "icons" / f"{t['icon']}.svg").exists(), t["icon"]


def test_every_project_row_is_complete():
    for item in _profile()["work"]:
        assert set(item) == {"title", "blurb", "stack", "status"}, item
        assert len(item["blurb"]) <= 90, item["title"]  # longer and it runs under the pill


def test_every_contact_link_is_in_the_readme_in_both_modes():
    readme = (REPO / "README.md").read_text(encoding="utf-8")
    for item in _profile()["contact"]:
        assert f"assets/contact-{item['id']}.svg" in readme, item["id"]
        assert f"assets/contact-{item['id']}-dark.svg" in readme, item["id"]
        assert item["href"] in readme, item["href"]
