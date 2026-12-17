---
name: promo-imagery-bot
description: >-
  Automatically capture at least 10 high-quality promotional images of the
  current program and save them into a dedicated `promo/` folder in the
  project. Reuses an existing screenshot or rendering pipeline when present,
  or builds an efficient, repeatable capture pipeline tailored to the project's
  stack (web, WebGL/Canvas, desktop GUI, game engine, CLI/TUI, or mobile),
  audits every shot for visual quality, and generates a `promo/manifest.json`
  and `promo/README.md` gallery. Use when the user asks for promo images,
  promotional screenshots, store/marketing visuals, a screenshot pipeline, or
  invokes /promo-imagery-bot or $promo-imagery-bot.
license: MIT
metadata:
  author: Otterdays
  version: "1.0.0"
---

# Promo Imagery Bot (`promo-imagery-bot`)

Capture **at least 10 distinct, promo-ready images** of the current project using an efficient, repeatable rendering pipeline, and store them cleanly in a dedicated `promo/` folder inside the project.

## Core Rules

1. **Minimum 10 distinct images.** Never stop at 3–5 shots. Every image must show a meaningfully different screen, angle, state, feature, or moment of the real program.
2. **Real renders only.** Capture the actual running program—never fabricate fake AI mockups unless the user explicitly asks for concept art.
3. **Dedicated project folder.** Output all promotional images into `<project-root>/promo/` (or reuse an existing promo directory like `docs/promo/` if the repo already standardizes on one). Keep the folder clean: numbered final images, `manifest.json`, and `README.md`.
4. **Reuse before rebuilding.** If the project already has a screenshot script, Playwright/Puppeteer visual harness, camera rig, or render pipeline, extend or run it instead of reinventing one.
5. **Efficient single-session capture.** Boot the app, dev server, browser, or engine **once** and drive it through all 10+ shots in a single run. Never cold-start the whole stack per screenshot.
6. **Zero repo pollution.** Keep any newly scaffolded capture script self-contained (e.g., `promo/capture.*` or `scripts/capture-promo.*`), avoid adding heavy runtime dependencies to the app's production `dependencies`, and tear down all background processes before finishing.
7. **Always visually verify.** Inspect the captured images before declaring victory. Reject and re-shoot any blank frames, loading spinners, error banners, debug overlays, clipped UI, or near-duplicates.

---

## Workflow

Follow these 6 steps in order.

### Step 1: Inspect the Project & Existing Pipelines

Quickly identify what the project is and how it renders:

1. **Stack detection:** Check manifests (`package.json`, `Cargo.toml`, `pyproject.toml`, `ProjectSettings/`, `project.godot`, `pubspec.yaml`, `CMakeLists.txt`, `Makefile`, etc.) and entry points to classify the program:
   - **Web App / SPA / Static Site** (Next.js, Vite, Astro, React, Svelte, HTML)
   - **WebGL / Canvas / Three.js / Phaser / PixiJS Game**
   - **Desktop GUI** (Electron, Tauri, GTK, Qt, Pygame, SDL, Dear ImGui)
   - **Game Engine** (Unity, Godot, Unreal, Bevy, Love2D)
   - **CLI / TUI** (Terminal apps, Bubbletea, Ratatui, Rich, Textual)
   - **Mobile** (Android, Flutter, React Native)
2. **Existing pipeline check:** Look for `promo/`, `screenshots/`, `scripts/capture*`, `playwright.config.*`, `cypress*`, `vhs`, `*.tape`, or engine recorder scripts. Reuse what works.
3. **Output directory:** Default to `<project-root>/promo/`. Create it if it does not exist.

### Step 2: Plan a 10+ Shot List

Before writing or running capture code, map out **at least 10 purposeful shots** tailored to the program. Consult [references/shot-composition-guide.md](./references/shot-composition-guide.md) for framing and aspect ratio targets.

Use this baseline blueprint and adapt each slot to the actual program:

| # | Filename | Purpose |
| -: | --- | --- |
| 01 | `01-hero-wide.png` | Flagship hero shot (16:9 or 16:10) with strong visual focus and clean composition |
| 02 | `02-entry-or-title.png` | Title screen, landing view, or primary dashboard |
| 03 | `03-core-action-a.png` | Core loop / primary workflow in active use |
| 04 | `04-core-action-b.png` | Second high-interest action moment or state |
| 05 | `05-feature-highlight-a.png` | Standout feature, tool panel, or mechanic close-up |
| 06 | `06-feature-highlight-b.png` | Secondary feature, progression, editor, or customization view |
| 07 | `07-variety-scene-a.png` | Alternate level, biome, dataset, theme (e.g., light/dark), or perspective |
| 08 | `08-variety-scene-b.png` | Another distinct environment, camera angle, or rich state |
| 09 | `09-detail-or-responsive.png` | Compact/mobile layout, HUD/inspector detail, or settings/controls |
| 10 | `10-showcase-climax.png` | Peak visual spectacle, populated end-state, or social/OG card frame |

Add bonus shots (`11-...`, `12-...`) if the program has additional signature modes worth showing.

### Step 3: Reuse or Scaffold an Efficient Rendering Pipeline

Select the fastest reliable capture driver for the project's stack. Consult [references/capture-pipelines.md](./references/capture-pipelines.md) for concrete, ready-to-use templates.

- **Web / WebGL / Canvas:** Headless Chromium via Playwright (or Puppeteer) reusing **one** browser instance and page/context across all shots. Start the dev/preview server once, wait for fonts + network idle + `requestAnimationFrame` settle, inject deterministic state/camera hooks if helpful, capture at `1920x1080` (or `1600x1000`, `deviceScaleFactor: 1` or `2`), and shut down the server cleanly on exit.
- **Desktop GUI (Linux/Headless):** Launch once under `xvfb-run` (or active display) at `1920x1080x24`, drive states via CLI flags, IPC, or scripted input, and capture via native framebuffer dump (`capturePage`, `pygame.image.save`) or `import`/`scrot`/`grim`.
- **Game Engines (Unity / Godot / Bevy):** Drive a single headless or windowed run through an automated camera-bookmark / scene-list script that steps through each shot and writes crisp PNGs directly from the render target.
- **CLI / TUI:** Use `vhs`, `freeze`, `termshot`, or headless PTY + HTML/SVG-to-PNG rendering with realistic sample data (never empty prompts).
- **Mobile / Android:** Run against an emulator or connected device once, navigate through screens via deep links / UI Automator / `adb shell input`, and pull frames via `adb exec-out screencap -p`.

**Pipeline hygiene:**
- Save the reusable pipeline script in `promo/capture.<ext>` (or `scripts/capture-promo.<ext>`) so future runs take a single command.
- Keep temporary state, test fixtures, or dev-only query params clean—never leave debug cheats enabled in production behavior.
- Seed realistic demo data if the app starts empty so screenshots look alive and populated.

### Step 4: Execute the Capture Run

1. Run the capture pipeline and confirm it exits cleanly with zero orphaned background servers/processes.
2. Verify all outputs land inside `promo/` with clean, sortable, descriptive filenames (`01-hero-wide.png` through `10-...png`).
3. Prefer lossless **PNG** as the primary master format (`>= 1280x720`, target `1920x1080` or `1600x1000`). Only convert to `.webp`/`.jpg` additionally if the user asks for web-optimized copies.

### Step 5: Automated & Visual Quality Audit

1. Run the verification helper script bundled with this skill to check count (`>= 10`), image validity, resolution, file size, and duplicate hashes—and to generate `promo/manifest.json` and `promo/README.md`:
   ```bash
   python3 <skill-dir>/scripts/verify_promo_set.py <project-root>/promo --write-index
   ```
2. **Visually inspect every captured image** (read/view the PNGs directly). Reject and re-capture any shot that has:
   - Blank, black, white, or unrendered WebGL/canvas frames
   - Loading spinners, skeleton placeholders, or half-loaded fonts/images
   - Console error overlays, red boxes, `localhost` error pages, or unintended FPS/debug HUDs
   - Clipped text, broken layout, or empty "No data yet" states
   - Near-duplicate framing of another shot in the set
3. Fix the pipeline timing, camera, or seeded state and re-run only the weak shots (or the full fast pipeline) until all **>= 10** images pass.

### Step 6: Handoff

Report concisely to the user:
1. Where the promotional images were saved (`promo/`), total count, and resolution(s).
2. A brief summary of the 10+ shots captured.
3. The exact one-line command to re-run the rendering pipeline later.
4. Any caveats (e.g., software WebGL fallback used, seeded mock data, or optional shots they might want next).
