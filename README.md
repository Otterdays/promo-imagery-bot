# Promo Imagery Bot

An AI agent skill that automatically captures **at least 10 high-quality promotional images** of whatever program you are working on and organizes them into a dedicated `promo/` folder inside the project.

If the project already has a screenshot or rendering pipeline, the agent reuses it. Otherwise, it scaffolds a fast, single-session capture pipeline tailored to the project's stack (web apps, WebGL/Canvas games, desktop GUIs, game engines, CLI/TUI tools, or mobile apps), visually audits every capture, and generates a `promo/manifest.json` + `promo/README.md` gallery.

## What's Inside

```text
promo-imagery-bot/
├── SKILL.md                                # Core 6-step promotional capture workflow
├── references/
│   ├── capture-pipelines.md                # Single-session capture recipes (Playwright, Xvfb, Godot/Unity, CLI/TUI, Android)
│   └── shot-composition-guide.md           # Resolution specs, framing rules, and visual audit criteria
└── scripts/
    └── verify_promo_set.py                 # Zero-dependency verifier + manifest.json / README.md generator
```

## Installation

### Antigravity / Claude Code / Codex / Agent Skills Standard

Clone or symlink this repo into your skills directory:

```bash
# Global install
git clone https://github.com/Otterdays/promo-imagery-bot.git ~/.agents/skills/promo-imagery-bot

# Or workspace-local install
git clone https://github.com/Otterdays/promo-imagery-bot.git .agents/skills/promo-imagery-bot
```

## Usage

Once installed, ask your agent to generate promotional imagery for any project:

- *"Use `promo-imagery-bot` to capture at least 10 promo images of this app into `promo/`."*
- *"Build a fast screenshot pipeline for this game and capture a full promotional image set."*
- *"Refresh the promo screenshots in `promo/` and verify they're clean."*

## Verifier Script

You can also run the bundled verification helper standalone (Python 3 stdlib only):

```bash
python3 scripts/verify_promo_set.py /path/to/project/promo --write-index
```

It verifies that at least 10 valid, non-duplicate, decent-resolution images exist and writes `promo/manifest.json` and `promo/README.md`.
