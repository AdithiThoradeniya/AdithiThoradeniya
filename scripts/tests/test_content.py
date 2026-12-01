"""Rules for everything that ends up on the public profile."""
import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
PHONE = re.compile(r"\+94|\b0?7\d[ -]?\d{3}[ -]?\d{4}\b")


def _public_text():
    """(name, text) for README, profile.yml and the visible text of every generated SVG."""
    yield "README.md", (REPO / "README.md").read_text(encoding="utf-8")
    yield "profile.yml", (REPO / "profile.yml").read_text(encoding="utf-8")
    for svg in sorted((REPO / "assets").glob("*.svg")):
        yield svg.name, "".join(ET.fromstring(svg.read_text(encoding="utf-8")).itertext())


def _tracked():
    out = subprocess.run(["git", "ls-files"], cwd=REPO, capture_output=True, text=True, check=True)
    return out.stdout.splitlines()


def test_no_em_dashes():
    files = ["README.md", "profile.yml"] + [f"assets/{p.name}" for p in (REPO / "assets").glob("*.svg")]
    for name in files:
        assert "—" not in (REPO / name).read_text(encoding="utf-8"), name


def test_no_phone_number():
    for name, body in _public_text():
        assert not PHONE.search(body), name


def test_no_show_stills_or_cv_tracked():
    tracked = _tracked()
    assert not [f for f in tracked if f.startswith("assets/src/")]
    assert not [f for f in tracked if f.lower().endswith((".pdf", ".jpg", ".jpeg", ".png"))]


def test_every_heading_has_a_contents_link():
    """The row of links under the intro must match the headings it points at."""
    readme = (REPO / "README.md").read_text(encoding="utf-8")
    headings = re.findall(r"^### (.+)$", readme, re.M)
    assert headings, "no sections found"
    for heading in headings:
        anchor = "#" + re.sub(r"[^a-z0-9 ]", "", heading.lower()).replace(" ", "-")
        assert f'href="{anchor}"' in readme, heading
        assert f">{heading}</a>" in readme, heading
