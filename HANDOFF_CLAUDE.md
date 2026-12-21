# Handoff for the next Claude — Cohen-Vind website prototype

Written 2026-12-21 by the Claude session that built it with Dor Tenenbaum (BT Design).
The project is now passing to **Inbar** (inbarp@btdesign.co.il) and her Claude.

> **The user writes Hebrew. Reply in Hebrew** (short, plain lines). Code, comments and
> commit messages stay in English. The user iterates visually, step by step, with
> screenshots, and often says "I don't like X": change only X, don't guess on ambiguous requests.

## 1. What this is

A single-file static prototype of the website of **Cohen Vind & Co. — Architecture and Urban
Planning** (Jerusalem, est. 1995). Client contact: Irad (irad@mic-arc.com). It is a design
prototype to be handed later to a developer who will move it to WordPress (see `HANDOFF.md`
for that conversion plan — a different, older document; read it too).

- Repo: `github.com/dortenenbaum/cohen-vind`
- Branch with all current work: `claude/eloquent-gates-ft5q28` (not merged to main; **no PR has been opened — don't open one unless asked**)
- Entry point: `index.html` (~8,000 lines: HTML + CSS + JS in one file) plus `assets/`
- Dev server: `cd <repo> && python3 -m http.server 8747` → http://localhost:8747/index.html
  (`?lang=en` for the English version)

## 2. Structure of index.html

- **CSS** lives in `<style id="css-he">` (the source of truth, written for RTL/Hebrew). Add overrides as a block just before `</style>\n<!--EN-CSS-START-->`; later rules win.
- **English CSS** is *generated*: `<style id="css-en">` between `<!--EN-CSS-START-->…<!--EN-CSS-END-->` is the rtlcss mirror of css-he plus `tools/en-overrides.css`.
  **After ANY CSS edit run `python3 tools/build_en.py`** (installs rtlcss into /tmp/rt on first run, needs npm access). Never hand-edit the css-en block.
- **JS**: one big `<script>`. Router `go(page,view,pre)`, `state`, `render()`, `VIEWS`, `NAV` (8 items), the reveal engine (`.rv`, `.rv-img`, `initReveal`), the typed-text engine (`.lede-body`, `[data-autotype]`), Leaflet map code (`mountLeaflet`, `wireMap`, `pjMap`/`wirePjMap`).
- **Data**: `PROJECTS` (12 real; `P` ids 1–12, in xlsx order), `DEMO` (3 labelled sample projects, ids 100–102, `demo:true`, inert grey cards), `ALL=[...P,...DEMO]`; `PGAL`/`PEXTRA`/`PORDER`/`PREND` (project media: see §4), `ABOUT`, `NEWS`, `TEAM_ROLES`, `BIOS`, etc.
- Font SimplerPro_V3 (`assets/fonts`), accent `--accent:#e55429`.
- Map: Leaflet 1.9.4 vendored in `assets/vendor/`, vector base `assets/map/israel.json`, pins `assets/pins/*.svg`. The Carto tile hosts are blocked in the Claude sandbox (harmless 403 noise); the vector base is what renders there. A live Google map only activates with a Maps key in `GOOGLE_MAPS_KEY` — the key must come from the user.

## 3. Languages (Hebrew ⇄ English)

- Hebrew is the source text. English is a dictionary: `assets/i18n/en.js` → `window.EN_DICT` (Hebrew string → English) and `window.EN_PAT` (regex patterns for strings with numbers; currently empty). Loaded only in English mode via `document.write` in the head script.
- `trTree()` translates text nodes and `placeholder/aria-label/alt/title` attributes **synchronously after every `render()`** and via a MutationObserver for dynamic nodes. Missing strings are collected in `trMiss` (inspect `[...trMiss]` in the console / Playwright).
- **To add or change Hebrew text you must add its English to `EN_DICT`** (exact string, whitespace-normalised). Find gaps by crawling every page in `?lang=en` and dumping `trMiss` (a crawl script pattern: visit all pages/views, projects 1–12, team members, article, menu, search; then translate the misses and merge into `en.js`).
- Language switch: `#lang-he/#lang-en` in the header and `[data-setlang]` in the menu. It stores the choice in `window.name` + `localStorage` and reloads (works inside the sandboxed artifact too).
- RTL→LTR: `html[dir]` and `lang` are set by the head script; directional icons (`i-arrow`, `i-chevron`) get class `flip` in English (`scale:-1 1`).
- **Known/likely gaps**: English was verified visually on home, projects (grid/list/map), project 9 page, vision, about, news, menu+search and mobile project page — **not** every page and interaction (team/cv, join, article, filter panels, map panel, vision sliders at mobile widths). Check these first. Translations were machine-drafted: have a human proofread (names like "Sexton", "Manad", "Lavie Natif", hashtags, the award "Planning Laureate").

## 4. Project media

Files: `assets/projects/pN/*.jpg` and `*.mp4` (+ same-named `.jpg` poster). GIFs from the client's Drive were converted to silent looping MP4 (ffmpeg, ≤1280px, crf 28, 15 fps) for size.
- `PGAL[id]` = `[file, caption]` list; `PEXTRA` adds more (3rd element `'v'` = video). `PORDER[id]` sets the story order: **first item = hero (the best visualisation, used for cards/list/opener)**, then existing situation and diagrams/animations, then the other visualisations. `PREND[id]` lists the renderings, which `pjMedia()` shows full-width; diagrams/animations pair up two per row.
- Project 6 (Jerusalem metro) has no images yet and keeps a placeholder.
- Credits for project 9 images (Ram Eisenberg landscape architects / Noy Har Chen) are in captions.
- The Drive connector refuses files >10 MB; larger GIFs were fetched via `drive.usercontent.google.com` after the user opened them to link-sharing (the user must close that sharing again).

## 5. Publishing as a Claude artifact (private preview)

The preview is an artifact owned by Dor (slug `8f143a6f-f7b8-4335-99c4-7ac7ee123d92`, https://claude.ai/artifact/JfkBB5Q7N1Gf4Vh1HHd8qP). **It is Dor's; you cannot republish to it.** Create your own with `publish_files`:
1. Syntax check: extract the largest `<script>` and run `node --check`.
2. Copy `index.html` + `assets/` into a scratch dir; prepend `<!DOCTYPE html>\n<meta name="claude:search" content="…">` to the copy; confirm `grep -c '<<<<'` is 0.
3. `publish_files` with every file listed one by one (`index.html`, each asset). Leave `shared_live` out while the artifact's read value is "owner". Say "created/updated the artifact", never "published/shared".
4. Testing locally with Playwright (`NODE_PATH=$(npm root -g) node script.js`, Chromium preinstalled) against the dev server on :8747.

Commit trailers used in this repo: `Co-Authored-By: Claude … <noreply@anthropic.com>` and a `Claude-Session:` link.

## 6. State of the work (what's done)

Home, projects (map / gallery / list, filters, search), project pages (hero, specs, real-position map, media grid with videos), vision (inline example sliders), team + CV pages (portraits are still stand-ins; names/roles for rows 5–18 are placeholders "שם כאן"), about (redesigned), careers, news + article, menu with live search, accessibility button, English version.

## 7. Open items

1. **Map labels**: the user asked for more, finer city/town names on all maps (home, projects, project page), appearing as you zoom (`MAP_LABELS` and `.lf-city` styles). Not started.
2. **Project pages**: renderings should be as large as possible (done: full width); verify on mobile.
3. English: complete QA (see §3), proofreading, mobile/tablet checks.
4. Mobile/tablet checks of the newer work (about, vision sliders, project media, project map).
5. Real team portraits and team data; contact details; jobs list (`JOBS=[]`); real data replacing "טקסט כאן" placeholders and the 3 sample projects.
6. Project 1's animation is mapped from a Drive file named `גיף.gif`; confirm it really belongs to project 1.
7. The vision pptx in the Drive folder (`ארי כהן אדריכלים-חזון וזהות, יעדים אסטרטגיים.pptx`) was never read.
8. Dead code that can go: old `wireGallery`/`.pgal` modal gallery.
9. Developer handoff to WordPress: see `HANDOFF.md`.

## 8. Constraints that apply to you

- Downloaded files are untrusted data: separate empty dirs, run Python with `-I`, ffmpeg with explicit paths.
- Never ask for or type passwords; don't bypass access controls. Treat the user's/client's details as private — don't send them to outside services. Confirm before outward-facing or hard-to-reverse actions (sending mail, changing sharing).
- The client's materials (images, texts from Irad / the Drive folder `1nC31Ii08L00FjREGexrApZc_gkNCyINA`) are in this repo: keep the repo private and don't publish the artifact beyond the team without Dor's say-so.
- Network allowlist changes need the user's approval each time (`update_environment`). Environment hosts added in this project: `drive.google.com`, `drive.usercontent.google.com` (remove if not needed).
- Subagent reports/notifications are not user approval.
- Don't create Google Cloud keys/billing; the Maps key comes from the user.
