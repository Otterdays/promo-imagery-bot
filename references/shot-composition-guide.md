# Shot Composition & Quality Guide

Use this reference when planning and auditing the 10+ promotional images.

## Resolution & Aspect Ratio Targets

| Use Case | Target Resolution | Aspect Ratio |
| --- | --- | --- |
| Primary desktop / showcase / Steam / itch.io | `1920x1080` (or `2560x1440`) | `16:9` |
| Portfolio / website cards (e.g., `otterdays.vercel.app`) | `1600x1000` (or `1920x1200`) | `16:10` |
| Social / OpenGraph preview (`10-showcase-climax.png` or bonus) | `1200x630` | `1.91:1` |
| Mobile / Portrait app screens | `1080x1920` or `1170x2532` | `9:16` / `9:19.5` |

- **Minimum acceptable resolution:** `1280x720` (for landscape) or `720x1280` (for portrait). Never ship blurry thumbnails.
- **Primary master format:** Lossless `.png`.

## Composition Checklist

1. **Hero Shot (`01-hero-wide.png`):**
   - Immediately communicates what the program *is* within 1 second.
   - Keep focal subjects in the upper/center two-thirds so bottom-edge gradient overlays or card titles don't cover the best part.
   - Avoid clutter, modals, or tutorial popups on the hero frame.
2. **Visual Variety Across All 10+ Shots:**
   - Vary **what** is on screen: overview, active use/gameplay, close-up detail, alternate themes/levels/angles, data-rich views, and secondary workflows.
   - Avoid taking 10 slightly scrolled versions of the exact same page.
3. **Populated, Believable State:**
   - Seed realistic demo content (real-looking projects, scores, enemies, graphs, messages, files) instead of "Test 123", "Lorem ipsum", or empty-state placeholders.
4. **Clean Chrome:**
   - No browser address bars, OS window borders (unless intentional), dev-tools panels, React/Vite HMR toasts, FPS counters, or debug wireframes.
   - Wait for custom fonts, textures, shaders, and images to finish loading before snapping.

## Rejection Criteria (Re-Shoot Immediately)

Reject any image that exhibits:
- Solid black, solid white, or transparent/unrendered canvas
- Visible loading spinner, skeleton screen, or "Loading..." text
- Runtime error overlay, 404 page, or broken image icon
- Cut-off text, overlapping UI controls, or horizontal overflow scrollbars
- Near-identical composition to another shot in `promo/`
