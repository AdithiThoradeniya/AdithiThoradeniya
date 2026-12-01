"""Colour tokens, all drawn from one five colour palette.

    #203A3B teal    #455F5B sage    #F0D6BB paper    #4F4546 brown    #20202A night

A few tints and shades of those five appear where a flat palette colour would not carry
enough contrast: paper dimmed for secondary text on teal, and sage lifted for the figure,
which is the one thing drawn straight onto the GitHub page rather than onto a panel.
Tool logos are the deliberate exception: they keep their own official colours.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Tuple

TEAL = "#203A3B"
SAGE = "#455F5B"
PAPER = "#F0D6BB"
BROWN = "#4F4546"
NIGHT = "#20202A"

PAPER_DIM = "#C7AE93"   # paper, shaded: labels on teal
PAPER_SOFT = "#E3CDB4"  # paper, barely shaded: body copy on night
SAGE_LIFT = "#6F8A84"   # sage, lifted: legible on the light page and the dark one alike
SAGE_PALE = "#8CA59E"   # sage, lifted further: secondary text on night


@dataclass(frozen=True)
class Banner:
    """The dark panel at the top."""
    night: str    # gradient start, behind the sea
    top: str      # gradient middle
    bottom: str   # gradient end, behind the name
    label: str
    value: str
    bullet: str


@dataclass(frozen=True)
class Pill:
    fill: str
    line: str
    label: str
    value: str


@dataclass(frozen=True)
class Theme:
    ink: str         # headings, always on a board or panel
    text: str        # body copy on a board or panel
    muted: str       # secondary copy on a board or panel
    figure: str      # the one mark drawn on the bare page
    board: str       # the panel behind the walls
    board_edge: str
    panel: str       # project row background
    border: str
    accent: str      # shipped
    open_: str       # in progress
    rings: Tuple[str, str, str]
    pill: Pill
    banner: Banner


_BANNER = Banner(night=NIGHT, top=TEAL, bottom="#2A4A46", label=PAPER_DIM, value=PAPER, bullet=PAPER)

_PILL = Pill(fill=SAGE, line="#354B47", label=PAPER_DIM, value=PAPER)

LIGHT = Theme(
    ink=TEAL,
    text="#3A3233",
    muted=BROWN,
    figure=SAGE_LIFT,
    board=PAPER,
    board_edge="#C9B096",
    panel=PAPER,
    border="#C9B096",
    accent=SAGE,
    open_=BROWN,
    rings=(TEAL, SAGE, BROWN),
    pill=_PILL,
    banner=_BANNER,
)

# Only the project rows get a second version; everything else stays as it is in both modes.
DARK = Theme(
    ink=PAPER,
    text=PAPER_SOFT,
    muted=SAGE_PALE,
    figure=SAGE_LIFT,
    board=PAPER,
    board_edge="#C9B096",
    panel=NIGHT,
    border="#3A4A46",
    accent=SAGE_PALE,
    open_=PAPER_DIM,
    rings=(TEAL, SAGE, BROWN),
    pill=_PILL,
    banner=_BANNER,
)
