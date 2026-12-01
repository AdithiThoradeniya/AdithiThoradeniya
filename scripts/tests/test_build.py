import shutil
from pathlib import Path

import pytest
import yaml
from PIL import Image

from build import build

REPO = Path(__file__).resolve().parents[2]
EXPECTED = ["hero", "walls", "breach", "expeditions-header", "expedition-1", "expedition-2",
            "expedition-3", "expedition-4", "ticket-linkedin", "ticket-email", "ticket-portfolio"]


def _fixture_repo(tmp_path, with_portrait=True):
    shutil.copy(REPO / "profile.yml", tmp_path / "profile.yml")
    shutil.copytree(REPO / "assets" / "icons", tmp_path / "assets" / "icons")
    (tmp_path / "assets" / "src").mkdir()
    if with_portrait:
        img = Image.new("RGBA", (60, 60), (0, 0, 0, 0))
        img.paste((60, 50, 40, 255), (0, 20, 30, 60))
        img.paste((200, 170, 150, 255), (30, 24, 58, 28))   # a pointing arm
        img.save(tmp_path / "assets" / "src" / "eren-cutout.png")
    return tmp_path


def test_build_writes_every_asset_once(tmp_path):
    names = sorted(p.name for p in build(_fixture_repo(tmp_path)))
    assert names == sorted(f"{stem}.svg" for stem in EXPECTED)


def test_build_is_deterministic(tmp_path):
    root = _fixture_repo(tmp_path)
    first = {p.name: p.read_bytes() for p in build(root)}
    second = {p.name: p.read_bytes() for p in build(root)}
    assert first == second


def test_missing_portrait_fails_clearly_and_writes_nothing(tmp_path):
    root = _fixture_repo(tmp_path, with_portrait=False)
    with pytest.raises(SystemExit) as err:
        build(root)
    assert "eren-cutout.png" in str(err.value)
    assert not list((root / "assets").glob("*.svg"))


def test_every_icon_slug_in_profile_is_vendored():
    profile = yaml.safe_load((REPO / "profile.yml").read_text(encoding="utf-8"))
    tools = profile["hero"]["horizon"] + [t for w in profile["walls"] for t in w["tools"]]
    for t in tools:
        assert ("icon" in t) != ("mono" in t), t
        if "icon" in t:
            assert (REPO / "assets" / "icons" / f"{t['icon']}.svg").exists(), t["icon"]
