# AoT profile README Implementation Plan

> **For agentic workers:** execute inline, test-first, one commit per task. Steps use `- [ ]`.

**Goal:** Build the README, generated SVGs, tests and snake workflow described in
`docs/superpowers/specs/2026-12-01-aot-profile-readme-design.md`, then push to
`github.com/AdithiThoradeniya/AdithiThoradeniya` (push authorised by the user on 2026-12-01).

**Architecture:** `profile.yml` -> `scripts/build.py` -> `assets/*.svg`, ported from
`/Users/pavithranfrancis/Documents/PaviDev/Pavithran-Francis` (copied, never imported).

**Tech Stack:** Python 3.9, Pillow, NumPy, PyYAML, pytest; macOS Vision (Swift) for the cut-out;
headless Chrome for screenshots.

## Global Constraints

- No em dash (U+2014) in `README.md`, `profile.yml`, any `assets/*.svg`.
- No phone number anywhere in those files.
- `assets/src/` is gitignored; the Eren still and cut-out are never committed; the CV is never copied in.
- Theme SURVEY_CORPS: bg `#e8dfc8`, surface `#ded3b8`, ink `#2f4a3a`, accent `#6b4a2b`, text `#111111`, muted `#6f6a5c`.
- Every animated SVG has a `prefers-reduced-motion` rule.
- `<a><img></a>` on one line with no inner whitespace.

---

### Task 1: Scaffold, shared helpers, theme
**Files:** `.gitignore`, `scripts/requirements.txt`, `scripts/profile_assets/{__init__,svg,braille,icons,theme}.py`,
`scripts/tests/{conftest,test_svg,test_braille}.py`
- [ ] Copy `svg.py`, `braille.py`, `icons.py` and their tests from the reference; icons use `theme.ink`.
- [ ] Write `test_braille.py::test_fingertip_finds_rightmost_opaque_pixel` (synthetic RGBA image), watch it fail.
- [ ] Implement `braille.fingertip(path, cols, rows) -> Tuple[int, int]` (same crop/fit as `dot_grid`).
- [ ] `theme.py` with `Theme(bg, surface, ink, accent, text, muted)` and `SURVEY_CORPS`.
- [ ] pytest green, commit.

### Task 2: Eren cut-out and vendored icons
- [ ] Copy `~/Downloads/eren.jpg` to `assets/src/`, run the Swift Vision script from the scratchpad, crop + autocontrast to `assets/src/eren-cutout.png`.
- [ ] Vendor every icon slug from Simple Icons / Iconify into `assets/icons/`, write `LICENSES.md`.
- [ ] Commit icons only.

### Task 3: Renderers (test-first, one test file `test_renderers.py`)
Interfaces:
- `hero.render_hero(card: Dict, grid: np.ndarray, tip: Tuple[int,int], icons: Dict[str,str], theme) -> str`
- `walls.render_walls(walls: List[Dict], icons, theme) -> str`
- `breach.render_breach(theme) -> str`
- `expeditions.render_header(title, subtitle, theme) -> str`, `expeditions.render_row(exp: Dict, theme) -> str`
- `tickets.render_ticket(ticket: Dict, theme) -> str`
- [ ] For each: write tests (well-formed XML, title, reduced-motion where animated, unit-specific assertions from the spec), see them fail, implement, see them pass, commit.

### Task 4: build.py, profile.yml, content tests
- [ ] `test_build.py`: determinism on a synthetic cut-out, missing cut-out raises `SystemExit` naming the path, every icon slug vendored.
- [ ] `test_content.py`: em dash ban, phone ban, nothing under `assets/src/` tracked, no PDF tracked.
- [ ] Implement `build.build(root) -> List[Path]`, write `profile.yml`, run the build twice and diff.
- [ ] Commit.

### Task 5: README, snake workflow, visual check
- [ ] `README.md` per the spec layout; `.github/workflows/snake.yml` recoloured.
- [ ] Headless Chrome screenshots of every SVG (style stripped), tune hero dither, GFM preview.
- [ ] Commit.

### Task 6: Ship
- [ ] Merge `feat/aot-readme` into `main` (fast-forward), add remote, push `main`.
- [ ] Check the live profile: images load, cards readable in light and dark mode; trigger the snake workflow.
