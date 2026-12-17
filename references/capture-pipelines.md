# Capture Pipelines by Stack

Use the lightest, fastest pipeline that produces crisp, genuine renders of the running program in a **single session** (boot once, capture all 10+ shots, shut down cleanly).

---

## 1. Web Apps, SPAs & WebGL / Canvas Games (Playwright)

Playwright is the default choice for anything that runs in a browser (Next.js, Vite, Astro, React, Three.js, Phaser, PixiJS, Canvas 2D).

### Speed & Quality Best Practices
- **Build or preview once**, or start the dev server in a child process and kill it in a `finally` block.
- **Reuse one `browser` and `context`** across all 10+ shots.
- **Set explicit viewport:** `1920x1080` (16:9) or `1600x1000` (16:10). For UI-heavy apps, `1440x900` with `deviceScaleFactor: 2` gives razor-sharp Retina captures (`2880x1800`).
- **WebGL in headless Linux:** Launch Chromium with `--use-gl=angle --use-angle=swiftshader --enable-webgl --ignore-gpu-blocklist` if no hardware GPU is available, or omit `--use-angle=swiftshader` when a real GPU is present.
- **Wait deterministically:** Wait for `document.fonts.ready`, `networkidle` (or a specific selector), and 2–3 `requestAnimationFrame` ticks before calling `page.screenshot()`.
- **Hide noisy chrome:** Disable blinking cursors, dismiss cookie/onboarding banners, and pause unstable animations if needed (`animations: 'allow'` for Canvas/WebGL, `'disabled'` for static UI).

### Minimal Single-Session Playwright Template (`promo/capture.mjs`)

```js
import { spawn } from "node:child_process";
import { mkdirSync } from "node:fs";
import { chromium } from "playwright";

const OUT_DIR = "promo";
const URL = process.env.PROMO_URL || "http://127.0.0.1:4173";
mkdirSync(OUT_DIR, { recursive: true });

// Optional: boot preview server once if PROMO_URL is not already running
const server = spawn("npm", ["run", "preview", "--", "--port", "4173", "--host", "127.0.0.1"], {
  stdio: "ignore",
});

async function waitForServer(url, timeoutMs = 20000) {
  const start = Date.now();
  while (Date.now() - start < timeoutMs) {
    try {
      const res = await fetch(url);
      if (res.ok) return;
    } catch {}
    await new Promise((r) => setTimeout(r, 250));
  }
  throw new Error(`Timed out waiting for ${url}`);
}

const shots = [
  { file: "01-hero-wide.png", path: "/", setup: async (page) => {} },
  // Add 02..10+ with routes, clicks, state injection, or camera presets
];

let browser;
try {
  await waitForServer(URL);
  browser = await chromium.launch({
    headless: true,
    args: ["--enable-webgl", "--ignore-gpu-blocklist"],
  });
  const context = await browser.newContext({
    viewport: { width: 1920, height: 1080 },
    deviceScaleFactor: 1,
  });
  const page = await context.newPage();

  for (const shot of shots) {
    await page.goto(`${URL}${shot.path}`, { waitUntil: "networkidle" });
    await page.evaluate(() => document.fonts?.ready);
    if (shot.setup) await shot.setup(page);
    await page.evaluate(
      () => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)))
    );
    await page.screenshot({ path: `${OUT_DIR}/${shot.file}`, fullPage: false });
    console.log(`Captured ${shot.file}`);
  }
} finally {
  if (browser) await browser.close();
  server.kill("SIGTERM");
}
```

> **Tip for games:** Expose a tiny dev/query hook like `?promoShot=3` or `window.__promo?.loadPreset("boss-arena")` so the capture script can jump straight to 10 dramatic moments without brittle manual gameplay simulation.

---

## 2. Desktop GUI Apps (Electron, Tauri, GTK, Qt, Pygame, SDL)

- **Electron / Tauri:** Prefer native `webContents.capturePage()` or Playwright's `_electron.launch()` so captures are crisp and independent of window manager decorations.
- **Pygame / SDL / Raylib / Native OpenGL:** Add a `--promo-capture <dir>` CLI flag or small harness script that steps through 10 scenes/camera poses and dumps the framebuffer directly (`pygame.image.save(screen, path)`, `TakeScreenshot()` in Raylib, `glReadPixels`). Direct framebuffer dumps are 10x faster and cleaner than OS screen capture.
- **Headless Linux fallback (GTK / Qt / X11):** Run inside a virtual display:
  ```bash
  xvfb-run -a -s "-screen 0 1920x1080x24" bash -c '
    ./my-app &
    APP_PID=$!
    sleep 2
    import -window root promo/01-hero-wide.png
    # drive state via IPC / xdotool / CLI flags for shots 02..10
    kill $APP_PID
  '
  ```

---

## 3. Game Engines (Unity, Godot, Bevy)

- **Godot 4:** Write a small GDScript scene or autoload (`promo/capture.gd`) that iterates over camera markers/scenes, awaits 2 rendered frames (`await RenderingServer.frame_post_draw`), and calls `get_viewport().get_texture().get_image().save_png("res://promo/01-hero-wide.png")`. Run with `godot --resolution 1920x1080 --script promo/capture.gd`.
- **Unity:** Use a lightweight Editor or runtime `ScreenCapture.CaptureScreenshot` coroutine / `RenderTexture` batch script that steps through a list of `PromoShot` camera bookmarks and lighting/gameplay states at `1920x1080` or `2560x1440`, then exits.
- **Bevy:** Add a temporary or feature-gated screenshot system using `bevy::render::view::screenshot::Screenshot` driven by a resource queue of 10 camera/state presets.

---

## 4. CLI & TUI Programs

- **Best option (`vhs` / `freeze`):** Use Charmbracelet's `freeze` or `vhs` to render real command outputs into high-DPI PNGs with consistent terminal padding, theme, and typography.
- **Fallback (Python + Playwright):** Capture ANSI output from the real CLI commands, convert ANSI to styled HTML (e.g., `ansi-to-html` or a 30-line script), and render all 10 terminal cards in one headless browser session at `1600x1000` (`deviceScaleFactor: 2`).
- Always showcase **real executions** with rich, realistic sample inputs—help screens, interactive TUI views, tables, diffs, progress output, JSON/graph output, and edge-case highlights.

---

## 5. Mobile / Android Apps

- Use a running Android emulator or connected device via `adb`:
  ```bash
  adb exec-out screencap -p > promo/01-hero-wide.png
  ```
- Drive navigation cleanly via deep links (`adb shell am start -a android.intent.action.VIEW -d ...`), test instrumentation, or `adb shell input tap/swipe` in a single script so all 10+ screens are captured back-to-back.
- For Flutter, `integration_test` with `binding.takeScreenshot(...)` produces clean, deterministic frames.
