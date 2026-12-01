# Miraculous retheme of the profile README: design

Date: 2026-12-01. Replaces the Attack on Titan theme (kept as git tag `aot-v1`). Content scope,
projects, contact links, em dash ban and test rules from
`2026-12-01-aot-profile-readme-design.md` are unchanged unless stated here.

## Copyright rule

No drawing of Ladybug, Cat Noir, kwamis, any other character, or the show's logo. Every motif is
original and generic: a Paris night skyline (the Eiffel Tower is a public landmark), stars, simple
butterflies (dark purple = bugs, white = purified), a red yo-yo with black spots. Only short
two-to-four word phrases in the show's spirit; no lyrics.

## Decisions (all the recommended options)

| Topic | Decision |
|---|---|
| Hero | "Purified stack": dark butterflies fly in from the left, pass a spotted yo-yo and come out as her 8 logos, over a dotted Paris skyline with the Eiffel Tower. Caption `"Bye bye, little bugs!"` |
| Theme | Paris night (below) |
| Skills | The Miracle Box: three concentric hexagon tiers, inner = languages, middle = frameworks & data, outer = tools & ops |
| Divider | Purification strip once, before projects |
| Projects | Akuma case files: TRACE `IN PROGRESS` (purple butterfly), the other three `PURIFIED` (white butterfly) |
| Contact | "Call a hero" slips, red spotted stub `MEET AT / EIFFEL / TOWER` |
| Snake | light/dark pair in red shades |

## Theme PARIS_NIGHT

| Token | Value | Use |
|---|---|---|
| bg | `#141a2e` | card background (night navy) |
| surface | `#1d2542` | rows, skyline buildings |
| ink | `#f5f5f7` | logos, titles, purified butterflies |
| accent | `#e0283a` | ladybug red: labels, yo-yo, borders |
| text | `#e6e8f0` | body text |
| muted | `#8b93b0` | secondary text, dotted lines |
| spot | `#0b0b0f` | yo-yo and stub spots |
| akuma | `#8e5cc9` | dark butterflies, IN PROGRESS stamp |
| gold | `#f2c14e` | lit windows, stars, Eiffel Tower |

## Assets

`hero.svg`, `box.svg`, `purify.svg`, `cases-header.svg`, `case-1..4.svg`, `ticket-{linkedin,email,portfolio}.svg`.
No photo input any more: `braille.py`, the Eren cut-out and numpy are removed.

## Units

- `motifs.py`: `butterfly(cx, cy, size, fill, cls="")`, `yoyo(cx, cy, r, theme, cls="")`,
  `stars(x0, y0, x1, y1, count, seed, theme)` (deterministic LCG).
- `hero.render_hero(card, icons, theme)`: about 860 x 440. Title block top left (name, role,
  caption), stars, a dotted flight path at the band, 3 flapping dark butterflies, spinning yo-yo with
  a dotted string, 2 white butterflies, 8 white logos rising one by one with names, a dotted Paris
  skyline with gold windows and the Eiffel Tower along the bottom.
- `box.render_box(tiers, icons, theme)`: flat-top hexagon rings; logos evenly spaced along each
  ring's mid-hexagon starting half a step right of top centre; tier label on a navy plaque centred
  on the top edge of each ring's outer hexagon; gold clasp; centre text `N TOOLS`.
- `purify.render_purify(theme)`: 860 x 110 strip.
- `cases.render_header(title, subtitle, theme)`, `cases.render_row(case, theme)`: rows show
  `Case 0N`, title, stack, a stamp and a butterfly (white if purified, purple if in progress).
- `tickets.render_ticket(ticket, theme)`: 410 x 150.

## Motion

Butterflies flap, the yo-yo spins, stars twinkle, logos rise. Every animated SVG carries a
`prefers-reduced-motion` rule that stops it with everything visible.

## README

Hero; `## The Miracle Box` *Three tiers, one stack*; purify strip; `## Akuma case files`
*Every bug purified, latest first*; `## Call a hero` *Spots on. Pick a line.*; snake `<picture>`.
