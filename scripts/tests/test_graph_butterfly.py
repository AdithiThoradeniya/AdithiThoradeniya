import re
import xml.etree.ElementTree as ET

import pytest

from graph_butterfly import NotSnkOutput, convert, main

# Trimmed to the parts convert() touches, but structurally what Platane/snk emits.
SNK = (
    '<svg viewBox="-16 -32 880 192" width="880" height="192" xmlns="http://www.w3.org/2000/svg">'
    "<desc>Generated with https://github.com/Platane/snk</desc>"
    "<style>:root{--cs:#e0283a;--ce:#eef1f6}"
    ".c{fill:var(--ce);width:12px;height:12px}"
    ".s{shape-rendering:geometricPrecision;fill:var(--cs);animation:none linear 12900ms infinite}"
    ".s.s0{transform:translate(0px,-16px);animation-name:s0}"
    ".s.s1{transform:translate(16px,-16px);animation-name:s1}"
    ".s.s2{transform:translate(32px,-16px);animation-name:s2}"
    ".s.s3{transform:translate(48px,-16px);animation-name:s3}"
    "@keyframes s0{0%,99.22%{transform:translate(0px,-16px)}10.85%{transform:translate(208px,0px)}}"
    "</style>"
    '<rect class="c" x="0" y="0"/>'
    '<rect class="s s0" x="0.8" y="0.8" width="14.4" height="14.4" rx="4.5" ry="4.5"/>'
    '<rect class="s s1" x="1.8" y="1.8" width="12.3" height="12.3" rx="4.1" ry="4.1"/>'
    '<rect class="s s2" x="2.6" y="2.6" width="10.8" height="10.8" rx="3.6" ry="3.6"/>'
    '<rect class="s s3" x="3.0" y="3.0" width="9.9" height="9.9" rx="3.3" ry="3.3"/>'
    "</svg>"
)


def test_every_snake_segment_becomes_a_group():
    out = convert(SNK)
    assert not re.search(r'<rect class="s s\d"', out)
    assert len(re.findall(r'<g class="s s\d">', out)) == 4


def test_the_head_is_a_butterfly_and_the_tail_is_a_trail():
    out = convert(SNK)
    head = out.split('<g class="s s1">')[0]
    assert head.count('class="bw"') == 2          # two wings, only on the head
    assert out.count('class="bw"') == 2
    assert out.count("<circle") == 3              # three trailing motes
    assert "#455F5B" in out


def test_the_path_animation_is_left_untouched():
    """The butterfly must fly exactly the path the solver found."""
    out = convert(SNK)
    for rule in (
        ".s.s0{transform:translate(0px,-16px);animation-name:s0}",
        "@keyframes s0{0%,99.22%{transform:translate(0px,-16px)}10.85%{transform:translate(208px,0px)}}",
        ".s{shape-rendering:geometricPrecision;fill:var(--cs);animation:none linear 12900ms infinite}",
    ):
        assert rule in out


def test_wings_are_centred_in_the_cell():
    assert '<g transform="translate(8 8)">' in convert(SNK)


def test_flap_css_is_added_once_inside_the_style_block():
    out = convert(SNK)
    assert out.count("@keyframes flap") == 1
    assert out.index("@keyframes flap") < out.index("</style>")


def test_output_is_well_formed_and_deterministic():
    out = convert(SNK)
    ET.fromstring(out)
    assert out == convert(SNK)


def test_contribution_cells_are_not_touched():
    assert '<rect class="c" x="0" y="0"/>' in convert(SNK)


def test_it_refuses_anything_that_is_not_snk_output():
    with pytest.raises(NotSnkOutput):
        convert("<svg><style>.c{}</style></svg>")
    with pytest.raises(NotSnkOutput):
        convert(SNK.replace("<style>", "<notstyle>").replace("</style>", "</notstyle>"))


def test_main_rewrites_files_in_place(tmp_path):
    path = tmp_path / "graph.svg"
    path.write_text(SNK, encoding="utf-8")
    assert main([str(path)]) == 0
    assert '<g class="s s0">' in path.read_text(encoding="utf-8")


def test_main_without_arguments_is_an_error():
    assert main([]) == 2
