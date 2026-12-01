import shutil
from pathlib import Path

import yaml

from build import build

REPO = Path(__file__).resolve().parents[2]
EXPECTED = ["hero", "box", "purify", "cases-header", "case-1", "case-2", "case-3", "case-4",
            "ticket-linkedin", "ticket-email", "ticket-portfolio"]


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


def test_every_icon_slug_in_profile_is_vendored():
    profile = yaml.safe_load((REPO / "profile.yml").read_text(encoding="utf-8"))
    tools = profile["hero"]["horizon"] + [t for tier in profile["box"] for t in tier["tools"]]
    for t in tools:
        assert ("icon" in t) != ("mono" in t), t
        if "icon" in t:
            assert (REPO / "assets" / "icons" / f"{t['icon']}.svg").exists(), t["icon"]
