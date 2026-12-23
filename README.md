<div align="center">

<img src="./assets/hero-banner.svg" alt="promo-imagery-bot — Automated Promotional Screenshot Pipeline" width="100%" />

# promo-imagery-bot

**An AI agent skill that captures at least 10 distinct, promo-ready screenshots of any running program — organized into `promo/` with a verified manifest and Markdown gallery.**

[![Version](https://img.shields.io/badge/Version-1.0.0-6366F1?style=for-the-badge&labelColor=0F172A)](./SKILL.md)
[![License](https://img.shields.io/badge/License-MIT-22D3EE?style=for-the-badge&labelColor=0F172A)](./SKILL.md)
[![Agent Skill](https://img.shields.io/badge/Agent_Skill-Ready-6366F1?style=for-the-badge&labelColor=0F172A)](#quick-start)
[![Python](https://img.shields.io/badge/Python-3_Stdlib-F59E0B?style=for-the-badge&labelColor=0F172A&logo=python&logoColor=white)](#verifier-script)
[![Last Commit](https://img.shields.io/github/last-commit/Otterdays/promo-imagery-bot?style=for-the-badge&labelColor=0F172A&color=22D3EE)](https://github.com/Otterdays/promo-imagery-bot/commits/main)
[![Stars](https://img.shields.io/github/stars/Otterdays/promo-imagery-bot?style=for-the-badge&labelColor=0F172A&color=F59E0B&logo=github&logoColor=white)](https://github.com/Otterdays/promo-imagery-bot/stargazers)

<p align="center">
  <a href="#highlights">Highlights</a> &nbsp;·&nbsp;
  <a href="#how-it-works">How It Works</a> &nbsp;·&nbsp;
  <a href="#quick-start">Quick Start</a> &nbsp;·&nbsp;
  <a href="#usage">Usage</a> &nbsp;·&nbsp;
  <a href="#verifier-script">Verifier Script</a> &nbsp;·&nbsp;
  <a href="#project-structure">Structure</a> &nbsp;·&nbsp;
  <a href="#license">License</a>
</p>

</div>

---

## Highlights

| Capability | Outcome |
| :--- | :--- |
| **10+ Distinct Captures** | Plans a full shot list (`01-hero-wide.png` through `10-showcase-climax.png`+) covering hero, core loop, features, variety states, and responsive views. |
| **Real Renders Only** | Drives the actual running application — never fabricates mockups unless explicitly requested. |
| **Reuse-First Pipelines** | Detects and extends existing screenshot harnesses (`playwright`, `cypress`, `vhs`, engine rigs) before scaffolding anything new. |
| **Single-Session Efficiency** | Boots the server, browser, or engine once and shoots the full set in one pass with clean teardown. |
| **Multi-Stack Coverage** | Ships capture recipes for Web/SPA, WebGL/Canvas, Desktop GUIs, Game Engines, CLI/TUI tools, and Mobile (Android). |
| **Zero-Dependency Audit** | Includes a Python 3 stdlib verifier that validates PNG/JPEG/WebP dimensions, checks file sizes, catches SHA-256 duplicates, and writes `promo/manifest.json` + `promo/README.md`. |

---

## How It Works

```mermaid
flowchart LR
    A["1. Inspect Stack & Existing Pipelines"] --> B["2. Plan 10+ Shot List"]
    B --> C["3. Reuse or Scaffold Single-Session Pipeline"]
    C --> D["4. Execute Capture Run into promo/"]
    D --> E["5. Automated & Visual QA Audit"]
    E --> F["6. Write manifest.json & README.md"]
```

---

## Quick Start

Install the skill globally into your agent skills directory:

```bash
git clone https://github.com/Otterdays/promo-imagery-bot.git ~/.agents/skills/promo-imagery-bot
```

<details>
<summary><strong>Workspace-Local Installation</strong></summary>

Clone directly into a single project repository so teammates share the skill:

```bash
git clone https://github.com/Otterdays/promo-imagery-bot.git .agents/skills/promo-imagery-bot
```

</details>

---

## Usage

Once installed, prompt your agent from inside any project repository:

- *"Use `promo-imagery-bot` to capture at least 10 promo images of this app into `promo/`."*
- *"Build a fast screenshot pipeline for this game and capture a full promotional image set."*
- *"Refresh the promo screenshots in `promo/` and verify they're clean."*

### Baseline 10-Shot Blueprint

| # | Filename | Purpose |
| -: | :--- | :--- |
| 01 | `01-hero-wide.png` | Flagship hero shot (16:9 or 16:10) with strong visual focus |
| 02 | `02-entry-or-title.png` | Title screen, landing view, or primary dashboard |
| 03 | `03-core-action-a.png` | Core loop / primary workflow in active use |
| 04 | `04-core-action-b.png` | Second high-interest action moment or state |
| 05 | `05-feature-highlight-a.png` | Standout feature, tool panel, or mechanic close-up |
| 06 | `06-feature-highlight-b.png` | Secondary feature, progression, editor, or customization view |
| 07 | `07-variety-scene-a.png` | Alternate level, dataset, theme, or perspective |
| 08 | `08-variety-scene-b.png` | Another distinct environment, camera angle, or rich state |
| 09 | `09-detail-or-responsive.png` | Compact/mobile layout, HUD/inspector detail, or controls |
| 10 | `10-showcase-climax.png` | Peak visual spectacle, populated end-state, or OG card frame |

---

## Verifier Script

Run the bundled validator standalone using Python 3 (zero external dependencies):

```bash
python3 scripts/verify_promo_set.py /path/to/project/promo --write-index
```

### What It Checks

- Confirms at least `10` valid images (`--min-count` configurable) in `.png`, `.jpg`, `.jpeg`, or `.webp`.
- Parses binary headers to report exact width/height and warn on low-resolution (`< 800x450`) captures.
- Warns on suspiciously small files (`< 10 KB`, likely blank frames).
- Flags exact duplicates via SHA-256 hash comparison.
- With `--write-index`, generates `promo/manifest.json` and a formatted `promo/README.md` gallery.

> [!TIP]
> After running `verify_promo_set.py`, visually inspect every PNG for loading spinners, clipped UI, console overlays, or near-duplicate framing before shipping the set.

---

## Project Structure

```text
promo-imagery-bot/
├── assets/
│   └── hero-banner.svg                 # Bespoke GitHub-safe SVG hero banner
├── references/
│   ├── capture-pipelines.md            # Single-session capture recipes by stack
│   └── shot-composition-guide.md       # Resolution specs, framing rules & QA checklist
├── scripts/
│   └── verify_promo_set.py             # Stdlib verifier + manifest/gallery generator
├── .gitignore                          # Git ignore rules
├── README.md                           # Repository documentation
└── SKILL.md                            # Core 6-step promotional capture skill definition
```

---

## License

Licensed under the **MIT License** as declared in [`SKILL.md`](./SKILL.md).

<div align="center">
  <sub><a href="#promo-imagery-bot">↑ Back to top</a></sub>
</div>
