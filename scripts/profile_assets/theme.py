"""Survey Corps colour tokens: one theme, every card carries its own cream background."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Theme:
    bg: str       # cloak cream: card background
    surface: str  # darker cream: rows, ticket body
    ink: str      # forest green: Eren, logos, titles, borders
    accent: str   # leather brown: labels, wall names, stamps
    text: str     # near black body text
    muted: str    # secondary text, dashed lines


SURVEY_CORPS = Theme(
    bg="#e8dfc8",
    surface="#ded3b8",
    ink="#2f4a3a",
    accent="#6b4a2b",
    text="#111111",
    muted="#6f6a5c",
)
