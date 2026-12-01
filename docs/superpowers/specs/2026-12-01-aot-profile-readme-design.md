# Attack on Titan profile README for AdithiThoradeniya: design

Date: 2026-12-01. Status: approved in brainstorming, awaiting spec review.

## Goal

A GitHub profile README for `github.com/AdithiThoradeniya` themed on Attack on Titan. The
centrepiece is the shoreline scene where Eren points out across the sea, redrawn as braille dot art,
pointing at her tech stack on the horizon instead of the ocean.

## Decisions

| Topic | Decision |
|---|---|
| CV scope | Skills and projects only. No work history, education, achievements, grades or phone. |
| Contact | LinkedIn, email, portfolio. Never the phone number. |
| Projects | TRACE (FYP, no repo), FontDetective, bun-test-gen (`test-map`), Dressify (`dressify_backend`). Not `edu-sync`. |
| Theme | Survey Corps: cream, forest green, leather brown, black. One theme, every card has its own background. |
| Em dashes | Banned in README, `profile.yml` and every SVG, enforced by a test. |
| Hero | 8 logos on the horizon; caption "Beyond the stack are... more frameworks." |
| Skills | Three walls: Sina = languages, Rose = frameworks and data, Maria = tools and ops. |
| Projects card | Mission report rows with stamped status. |
| Contact card | Enlistment slips. |
| Extras | Wall breach divider once (before projects); snake workflow. No Titan powers, no easter egg, no contents card. |
| Approach | Port the pipeline from `/Users/pavithranfrancis/Documents/PaviDev/Pavithran-Francis` (copy and adapt, no cross-repo imports). |

## Page layout (README.md, top to bottom)

1. `assets/hero.svg`, full width.
2. `## The Walls` with `assets/walls.svg`. The alt text lists every skill.
3. `assets/breach.svg`, the divider.
4. `## Expeditions outside the walls`: `assets/expeditions-header.svg`, then
   `assets/expedition-1.svg` to `expedition-4.svg`. Each row except TRACE is wrapped in a link to its
   repo, written as `<a href="..."><img ...></a>` on one line with no inner whitespace.
5. `## The Scout Regiment is recruiting`: `assets/ticket-linkedin.svg`, `ticket-email.svg`,
   `ticket-portfolio.svg`, each wrapped in its link on one line.
6. The snake image from `https://raw.githubusercontent.com/AdithiThoradeniya/AdithiThoradeniya/output/snake.svg`.

Headings are plain text with no emoji or symbols. There are no in-page anchor links. A short
italic sub-line under each heading is allowed (e.g. *Three walls, one stack*).

## Content (profile.yml)

### Hero

- Portrait: `assets/src/eren-cutout.png` (gitignored). Start at `cols: 52`, `rows: 28`, `gamma: 1.2`,
  `outline: false`; tune by screenshot.
- Horizon logos, in order: React, TypeScript, JavaScript, Java, Spring Boot, Node.js, GraphQL,
  Playwright.
- Title: `ADITHI THORADENIYA`.
- Sub-line: `Software engineer · Scout Regiment, Full-stack Division`.
- Caption: `"Beyond the stack are... more frameworks."`

### Walls

- Wall Sina (inner) · Languages: JavaScript, TypeScript, Java, Python, SQL.
- Wall Rose · Frameworks & data: React, HTML5, CSS, Ant Design, Node.js, GraphQL, Spring Boot,
  RabbitMQ, MongoDB, MySQL.
- Wall Maria (outer) · Tools & ops: Playwright, Bruno, Postman, Figma, Git, GitHub, Bitbucket, Jira,
  Docker, GitHub Actions, Vercel.
- REST APIs, Unit Testing and CI/CD are left out (no logos; GitHub Actions covers CI/CD).

### Expeditions

| No. | Title | Stack | Status | Link |
|---|---|---|---|---|
| 57 | TRACE | Python · PyTorch · FastAPI | CLASSIFIED | none |
| 56 | FontDetective | Chrome extension · CDP · JavaScript | RETURNED | `github.com/AdithiThoradeniya/font-detective` |
| 55 | bun-test-gen | TypeScript · Bun · AST | RETURNED | `github.com/AdithiThoradeniya/test-map` |
| 54 | Dressify | Node.js · Express · MongoDB | RETURNED | `github.com/AdithiThoradeniya/dressify_backend` |

Each row also carries a one-line brief in its alt text (e.g. TRACE: explainable temporal graph
neural networks for suspense-ledger fraud detection).

### Tickets

| id | Title | Detail | Link |
|---|---|---|---|
| linkedin | LinkedIn | /adithi-thoradeniya | `https://www.linkedin.com/in/adithi-thoradeniya-5042b1325` |
| email | Email | send a raven | `mailto:adithithoradeniya@gmail.com` |
| portfolio | Portfolio | survey the territory | `https://portfolio-nu-indol-95.vercel.app` |

The raw email address does not appear on any card, only in the mailto link.

## Architecture

Python 3.9 compatible (`from __future__ import annotations`). Dependencies: Pillow, NumPy, PyYAML,
pytest, listed in `scripts/requirements.txt`. A local `.venv` is gitignored.

```
profile.yml
scripts/build.py
scripts/requirements.txt
scripts/profile_assets/
  theme.py         Theme dataclass + SURVEY_CORPS
  svg.py           copied unchanged: esc, num, text_width, text, document
  braille.py       copied; adds fingertip()
  icons.py         copied; logos drawn in theme.ink
  hero.py          new, derived from takeover.py
  walls.py         new, derived from orchestra.py
  breach.py        new
  expeditions.py   new, derived from repertoire.py
  tickets.py       adapted
scripts/tests/
assets/            generated SVGs (committed)
assets/icons/      vendored logos + LICENSES.md (committed)
assets/src/        source stills (gitignored)
.github/workflows/snake.yml
.gitignore
```

### Theme tokens (SURVEY_CORPS)

| Token | Value | Use |
|---|---|---|
| bg | `#e8dfc8` | card background (cloak cream) |
| surface | `#ded3b8` | raised rows, ticket body |
| ink | `#2f4a3a` | Eren dots, logos, titles, borders (forest green) |
| accent | `#6b4a2b` | labels, wall names, stamps, sub-lines (leather brown) |
| text | `#111111` | body text |
| muted | `#6f6a5c` | secondary text, dashed lines |

### Units

- `braille.dot_grid(path, cols, rows, invert, gamma, outline)`: unchanged behaviour. The hero uses
  `invert=True` so dots mark dark areas on the cream card.
- `braille.fingertip(path, cols, rows) -> (gx, gy)`: loads the cut-out, applies the same
  crop and fit as `dot_grid`, and returns the dot-grid coordinate of the right-most opaque pixel
  (ties broken by the smallest y). The hero draws the horizon from that point.
- `hero.render_hero(card, grid, tip, icons, theme) -> str`: Eren dots on the left, a dotted horizon
  (dots about 6px apart) from the fingertip to the right edge, 8 logos (34px) evenly spaced and
  sitting on the horizon, three rows of drifting dotted waves below, title block bottom right.
  About 860 x 460.
- `walls.render_walls(walls, icons, theme) -> str`: concentric semicircles centred near the
  bottom, inner to outer Sina, Rose, Maria. Each arc is a dashed line with dotted crenellation
  ticks. The label sits on a `textPath` just outside the arc, uppercase, in the accent colour.
  Logos are 26px with 9px names.
- `breach.render_breach(theme) -> str`: 860 x 140. A dotted brick wall along the bottom and an
  original dotted bald head with two eyes rising over the middle. The eyes blink every 5s.
- `expeditions.render_header(title, subtitle, theme)` and
  `expeditions.render_row(exp, theme)`: the header reads `SURVEY CORPS · MISSION LOG` above the
  title. Rows are 860 x 60: number, title, stack, and a rotated rubber stamp (RETURNED in ink,
  CLASSIFIED in accent with a dashed border).
- `tickets.render_ticket(ticket, theme)`: 410 x 150. `ENLIST` label, title, detail, perforated stub
  reading `REPORT TO / TROST`.
- `build.build(root) -> List[Path]`: reads `profile.yml`, writes every SVG, returns the paths. If
  the Eren cut-out is missing it exits non-zero with a message naming the expected path, before
  writing anything.

### Motion

CSS only, inside each SVG's `<style>`. Every animated SVG includes
`@media (prefers-reduced-motion:reduce)` that turns animation off and leaves everything visible.
Hero: dot rows fade in, logos rise one by one (0.25s stagger), waves drift. Breach: eyes blink.
No other card animates.

### Icons

Simple Icons (CC0) first. Gaps are fetched from `https://api.iconify.design/<set>/<name>.svg`
(MDI, Apache-2.0; Lineicons, MIT; or another permissive set), with every licence recorded in
`assets/icons/LICENSES.md`. Probable gaps: Playwright, Bruno, SQL (MDI database), Ant Design. A slug
with no file uses a `mono` monogram, declared explicitly in `profile.yml`.

### Eren still

1. Copy `/Users/pavithranfrancis/Downloads/eren.jpg` to `assets/src/eren.jpg`.
2. Run the Swift Vision cut-out script (kept outside the repo, in the session scratchpad) to make
   `assets/src/eren-cutout.png`.
3. Crop tight around the figure with the arm and fingertip inside the frame, then
   `ImageOps.autocontrast(img, cutoff=1)`. Record the crop box in a `profile.yml` comment.
4. `.gitignore` covers `assets/src/`.

### Snake workflow

Copy the reference `snake.yml`. Colours: grid empty cell `#e8dfc8`, contribution levels shaded
from light to forest green, snake `#6b4a2b`. It publishes `snake.svg` to the `output` branch. It
only works after the repo is pushed and Actions is enabled.

## Copyright and privacy

- The Eren still and its cut-out are never committed; only derived dot art is.
- No Wings of Freedom emblem, show logo, official artwork or soundtrack lyrics. Every motif is drawn
  from simple shapes.
- The CV is never copied into the repo. Only the content listed above is used.

## Testing

pytest, written before each unit:

- `test_svg.py`: escaping, `num` formatting (copied).
- `test_braille.py`: grid shape, invert, transparent pixels never dotted (copied), plus
  `fingertip` on a synthetic image with a known right-most pixel.
- `test_renderers.py`: each renderer returns well-formed XML (parsed with ElementTree) with the
  expected `<title>`. Animated SVGs contain a `prefers-reduced-motion` rule. Hero contains 8 logo
  groups and a horizon starting at the fingertip x. Walls contain all three wall labels. Expedition
  rows show the status text, and CLASSIFIED rows are drawn with the dashed stamp.
- `test_build.py`: the build is deterministic (two builds give byte-identical output) using a
  synthetic cut-out fixture, and a missing cut-out fails with a clear message. Every `icon` slug in
  `profile.yml` exists in `assets/icons/`.
- `test_content.py`: no em dash (U+2014) in `README.md`, `profile.yml` or any `assets/*.svg`. No
  phone number in `README.md`, `profile.yml` or any SVG `<text>`/`<title>` content (path data is
  not checked): fails on the string `+94` or the regex `\b0?7\d[ -]?\d{3}[ -]?\d{4}\b` (Sri Lankan
  mobile format). No file under `assets/src/` is
  tracked by git, and no PDF is tracked.

Manual checks before calling it done:

- `python scripts/build.py` run twice gives identical output.
- Headless Chrome screenshot of every SVG (a copy with `<style>` stripped).
- GFM preview via `gh api markdown -f text="$(cat README.md)" -f mode=gfm`.

## Git workflow

- Branch `feat/aot-readme`. Commit as work progresses, with the session's co-author line.
- No remote, no push, no GitHub repo creation until the user says so.
- Merge to `main` only with user approval.
- After any push (only when told): check the live profile for image loads and readability in light
  and dark mode.
