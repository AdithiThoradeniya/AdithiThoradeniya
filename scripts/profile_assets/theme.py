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
NAVY = "#1E3A6E"        # contact icon circles on the light page
NAVY_LIFT = "#2A4F8C"   # the same blue, lifted to stand off GitHub's near black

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
class Tile:
    """One square behind each logo in the stack grid."""
    fill: str
    edge: str
    ink: str      # replaces near black logo colours, and draws monograms
    lift: bool = False  # swap the few dark brand blues for lighter ones (dark tiles only)


@dataclass(frozen=True)
class Link:
    """A contact link drawn straight on the page."""
    badge: str    # icon circle
    glyph: str    # icon on the circle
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
    tile: Tile
    link: Link
    banner: Banner


_BANNER = Banner(night=NIGHT, top=TEAL, bottom="#2A4A46", label=PAPER_DIM, value=PAPER, bullet=PAPER)

# The figure is the one mark shared by both page colours: a beige deep enough to show on
# white and soft enough to sit quietly on GitHub's near black.
FIGURE = PAPER_DIM

LIGHT = Theme(
    ink=TEAL,
    text="#3A3233",
    muted=BROWN,
    figure=FIGURE,
    board=PAPER,
    board_edge="#C9B096",
    panel=PAPER,
    border="#C9B096",
    accent=SAGE,
    open_=BROWN,
    rings=(TEAL, SAGE, BROWN),
    tile=Tile(fill="#FBF4EC", edge="#E4D3BF", ink=NIGHT),
    link=Link(badge=NAVY, glyph=PAPER, label=TEAL, value=BROWN),
    banner=_BANNER,
)

# The stack, the project rows and the contact links get a second version; the banner and
# the figure stay as they are in both modes.
DARK = Theme(
    ink=PAPER,
    text=PAPER_SOFT,
    muted=SAGE_PALE,
    figure=FIGURE,
    board=PAPER,
    board_edge="#C9B096",
    panel=NIGHT,
    border="#3A4A46",
    accent=SAGE_PALE,
    open_=PAPER_DIM,
    rings=(TEAL, SAGE, BROWN),
    tile=Tile(fill="#1E2430", edge="#2C3442", ink=PAPER, lift=True),
    link=Link(badge=NAVY_LIFT, glyph=PAPER, label=PAPER, value=PAPER_DIM),
    banner=_BANNER,
)
