# Master prompt: Attack on Titan GitHub profile README

Paste this whole file into Claude (or say "follow MASTER_PROMPT.md") at the start of the session.
The CV will be uploaded in the same session.

---

## Your task

Build a very unique, Attack on Titan themed GitHub **profile README** for my friend. She is the
subject of the README; I am the one driving this session. Her CV is uploaded in this session: it is
the source of truth for her skills, projects and background.

The centrepiece: the shoreline scene where **Eren points out across the sea**, redrawn as dotted
(braille) ASCII art. In our version he is **pointing at her tech stack instead of the sea**: her
language, framework and tool logos sit on the horizon where the ocean would be.

## How we work (non-negotiable)

1. **Brainstorm first, build later.** Use the brainstorming skill. Do not write code until I have
   approved a design.
2. **Ask me about every decision, one question at a time**, each with 2 to 4 options and your
   recommendation first. Never batch several decisions into one question.
3. **Pitch ideas one by one** and get approval for each before moving on. Expect me to reject or
   change some.
4. After approval: write the spec, then the implementation plan, then build test-first.
5. **Do not push, create a GitHub repo, or set a remote until I say so.**

### Questions to ask me early (one at a time)

- Her GitHub username. A profile README only shows if the repo is named exactly like the username,
  so this folder will be renamed to match before it is pushed.
- Which parts of the CV to leave out (old jobs, grades, phone number, address). Show only what she
  is up to now unless I say otherwise.
- Which contact links to show (LinkedIn, email, portfolio). Never add her phone number.
- Which of her GitHub repos to feature. Look at them with `gh repo list <username>` and
  `gh api repos/<username>/<repo>` once I give you the username.
- Colour theme (see the idea bank).
- Whether to avoid em dashes in all text (I avoided them in my own README).
- The Eren reference still: I will supply it. Ask me for the file path.

## Idea bank (pitch these as options, do not assume them)

The centrepiece is fixed. Everything below is a menu to choose from.

**Hero: "Beyond the stack"**
- Eren as a braille dot silhouette on the left, arm outstretched to the right.
- A dotted horizon line runs from his fingertip across the card.
- Her tech logos rise along the horizon one by one (CSS fade-in, respecting `prefers-reduced-motion`),
  with small dotted waves underneath.
- Caption in his spirit, not a direct quote, e.g. "Beyond the stack are... more frameworks."

**Section ideas**
- **The Walls** (skills in tiers): Wall Maria = core languages, Wall Rose = frameworks,
  Wall Sina = tools and cloud. Drawn as three concentric wall arcs.
- **Expedition log** (projects): each project is a numbered "Expedition outside the walls" with
  stack, status (returned / in progress / classified) and a link.
- **Titan powers**: each "shifter" power maps to a strength (e.g. Attack = shipping fast,
  Founding = system design, Cart = endurance).
- **Year 850 timeline**: education and milestones as an in-world history scroll.
- **Recruitment poster** (contact): "The Scout Regiment is recruiting" ticket-style links.
- **Wall breach**: a Colossal Titan peeking over a dotted wall as a section divider.
- A hidden `<details>` easter egg (like my Robert Pattinson card) if she wants a joke layer.

**Colour themes**
- Survey Corps: forest green `#2f4a3a`, leather brown `#6b4a2b`, cloak cream `#e8dfc8`, black.
- The Rumbling: charcoal, ember orange, ash grey, bone white.
- Paradis night: navy, steel, gold, red.
- Use one theme that reads on both GitHub light and dark mode, or a `<picture>` light/dark pair.
  **All titles must stay readable in both modes.**

## Reference implementation: reuse it

My own profile README is a finished, working version of this pipeline:
`/Users/pavithranfrancis/Documents/PaviDev/Pavithran-Francis` (live at
github.com/Pavithran-Francis). Read it before proposing an architecture, and **copy and adapt** its
code into this repo (do not import across repos).

| File there | What it does |
|---|---|
| `profile.yml` | All content (text, skills, projects, links). Renderers read only this. |
| `scripts/build.py` | Reads `profile.yml`, writes every SVG into `assets/`. Deterministic. |
| `scripts/profile_assets/braille.py` | Photo to dot grid: alpha-bbox crop, unsharp mask, contrast stretch, Floyd–Steinberg dither, optional outline. Dots drawn as round-capped `M x y h0` path segments, not font glyphs, so they render identically everywhere. |
| `scripts/profile_assets/svg.py` | `text()`, `document()`, escaping, monospace width estimates. |
| `scripts/profile_assets/icons.py` | Loads vendored logo SVGs (joins **all** `<path d>` in a file; some logos have several) or draws a monogram fallback. |
| `scripts/profile_assets/takeover.py` | Portrait card with pulsing rings and a title block: closest to the Eren hero. |
| `scripts/profile_assets/orchestra.py` | Logos placed on arcs with `textPath` labels: adapt for the Walls. |
| `scripts/profile_assets/programme.py`, `repertoire.py`, `tickets.py` | Linkable row cards, track list, ticket-style contact cards. |
| `scripts/tests/` | pytest: renderers, determinism, no forbidden characters, every icon slug vendored. |
| `.github/workflows/snake.yml` | Contribution snake recoloured to the theme, published to an `output` branch. |
| `assets/icons/` + `LICENSES.md` | Simple Icons (CC0) vendored; MDI (Apache-2.0) and Lineicons (MIT) for gaps. |

Tooling: Python 3.9 compatible (`from __future__ import annotations`), Pillow, NumPy, PyYAML, pytest.
Fetch missing logos from `https://api.iconify.design/<set>/<name>.svg` and record the licence.

### Cutting the subject out of a still (macOS Vision)

Use this to isolate Eren (or her photo) before dithering. Save as a script outside the repo and run
`swift cutout.swift in.png out.png`:

```swift
import Foundation
import Vision
import CoreImage
import ImageIO
import UniformTypeIdentifiers

let args = CommandLine.arguments
let input = URL(fileURLWithPath: args[1]), output = URL(fileURLWithPath: args[2])
guard let ci = CIImage(contentsOf: input) else { fatalError("cannot read \(input.path)") }
let request = VNGenerateForegroundInstanceMaskRequest()
let handler = VNImageRequestHandler(ciImage: ci)
try handler.perform([request])
guard let result = request.results?.first else { fatalError("no subject found") }
let buffer = try result.generateMaskedImage(ofInstances: result.allInstances, from: handler, croppedToInstancesExtent: false)
let masked = CIImage(cvPixelBuffer: buffer)
guard let cg = CIContext().createCGImage(masked, from: masked.extent) else { fatalError("render failed") }
guard let dest = CGImageDestinationCreateWithURL(output as CFURL, UTType.png.identifier as CFString, 1, nil) else { fatalError("dest") }
CGImageDestinationAddImage(dest, cg, nil)
CGImageDestinationFinalize(dest)
print("ok \(cg.width)x\(cg.height)")
```

Tuning that worked for a noisy anime/film still: crop tight to the figure, then
`ImageOps.autocontrast(img, cutoff=1)`, then dither at roughly 52 x 28 cells with gamma around 1.2.
For a pointing pose, crop so the arm and fingertip stay inside the frame. Turn the outline off if it
makes the silhouette look boxy.

## GitHub README constraints we already hit

- **No JavaScript.** Animation only via CSS inside SVGs, which GitHub serves as `<img>`.
- **Every `<img>` gets wrapped in a link to the file.** An image inside `<summary>` therefore opens
  the SVG instead of toggling the `<details>`. Use text (an `<h2>` inside `<summary>`) for toggles.
- `<kbd>` is fixed at 11px and cannot be enlarged. Headings inside `<summary>` render inline.
- Heading anchors drop punctuation and symbols: `## V. Finale 𝄐` becomes `#v-finale-`. Check
  every in-page link on the live page.
- Whitespace inside `<a>…</a>` around an image shows as a stray underline. Keep `<a><img></a>` on
  one line with no inner spaces.
- Dark emoji vanish on dark backgrounds (a black 🕶️ looked like `--`). Prefer no emoji in titles.
- `raw.githubusercontent.com` caches for a few minutes after a push. A 404 right after pushing is
  usually the cache.
- Escape `&`, `<`, `>` in every SVG text node and `textPath` (a "Keys & Harp" label broke the XML).

## Copyright and privacy

- **Do not commit the Eren still or any screenshot from the show.** Keep source images under
  `assets/src/` and gitignore them (e.g. `assets/src/eren*`). Only the derived dot art is committed.
- Do not trace or embed the official Wings of Freedom emblem, the show logo or official artwork.
  Draw original motifs (simple wings, walls, waves) in SVG.
- No song lyrics from the soundtrack. Short in-world phrases ("Tatakae", "Shinzou wo sasageyo")
  are fine.
- Her CV is personal data. Use only what I approve for the README. Never commit the CV itself.

## Verifying before you call anything done

- `pytest` green, and `python scripts/build.py` produces identical output twice.
- Screenshot each SVG with headless Chrome. Animations freeze in headless mode, so screenshot a copy
  with the `<style>` stripped:
  `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars --virtual-time-budget=6000 --window-size=W,H --screenshot=out.png "file:///abs/path.svg"`
- Preview the README as GitHub renders it: `gh api markdown -f text="$(cat README.md)" -f mode=gfm`.
- After pushing (only when I say), check the live profile in the browser: images load, anchors
  resolve, `<details>` toggles, readable in light and dark mode.

## Housekeeping

- End commit messages with the co-author line Claude Code gives you in that session.
- Work on a branch; merge to `main` only when I approve.
- Expected end state: `README.md`, `profile.yml`, `assets/` (generated SVGs + vendored icons with
  licences), `scripts/` (renderers, build, tests), optional snake workflow, and a `.gitignore` for
  source stills and Python caches.
