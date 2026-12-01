"""Paris night colour tokens: one theme, every card carries its own navy background."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Theme:
    bg: str       # night navy: card background
    surface: str  # raised navy: rows, buildings
    ink: str      # white: logos, titles, purified butterflies
    accent: str   # ladybug red: labels, yo-yo, borders
    text: str     # body text
    muted: str    # secondary text, dotted lines
    spot: str     # black spots
    akuma: str    # purple: dark butterflies, work in progress
    gold: str     # lit windows, stars, the tower


PARIS_NIGHT = Theme(
    bg="#141a2e",
    surface="#1d2542",
    ink="#f5f5f7",
    accent="#e0283a",
    text="#e6e8f0",
    muted="#8b93b0",
    spot="#0b0b0f",
    akuma="#8e5cc9",
    gold="#f2c14e",
)
