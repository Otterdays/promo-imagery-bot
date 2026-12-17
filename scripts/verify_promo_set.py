#!/usr/bin/env python3
"""Verify a project's promo/ image set and optionally generate manifest.json + README.md.

Zero external dependencies (Python 3 stdlib only).
Checks:
  - At least N images (default: 10)
  - Valid PNG / JPEG / WebP headers and dimensions
  - Minimum resolution (default: 800x450) and non-trivial file size (default: >= 10 KB)
  - Exact duplicate detection via SHA-256
"""

from __future__ import annotations

import argparse
import hashlib
import json
import struct
import sys
from datetime import datetime, timezone
from pathlib import Path

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp"}


def get_image_size(path: Path) -> tuple[int, int] | None:
    data = path.read_bytes()
    if len(data) < 24:
        return None

    # PNG
    if data[:8] == b"\x89PNG\r\n\x1a\n" and data[12:16] == b"IHDR":
        w, h = struct.unpack(">II", data[16:24])
        return (w, h)

    # WebP (VP8, VP8L, VP8X)
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        chunk = data[12:16]
        if chunk == b"VP8X" and len(data) >= 30:
            w = 1 + int.from_bytes(data[24:27], "little")
            h = 1 + int.from_bytes(data[27:30], "little")
            return (w, h)
        if chunk == b"VP8 " and len(data) >= 30:
            w, h = struct.unpack("<HH", data[26:30])
            return (w & 0x3FFF, h & 0x3FFF)
        if chunk == b"VP8L" and len(data) >= 25:
            b0, b1, b2, b3 = data[21:25]
            w = 1 + (((b1 & 0x3F) << 8) | b0)
            h = 1 + (((b3 & 0x0F) << 10) | (b2 << 2) | ((b1 & 0xC0) >> 6))
            return (w, h)

    # JPEG
    if data[:2] == b"\xff\xd8":
        i = 2
        while i + 9 < len(data):
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            i += 2
            if marker in (0xD8, 0xD9, 0x01) or (0xD0 <= marker <= 0xD7):
                continue
            if i + 2 > len(data):
                break
            seg_len = struct.unpack(">H", data[i : i + 2])[0]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                if i + 7 <= len(data):
                    h, w = struct.unpack(">HH", data[i + 3 : i + 7])
                    return (w, h)
                break
            i += seg_len

    return None


def pretty_title(stem: str) -> str:
    parts = stem.split("-")
    if parts and parts[0].isdigit():
        parts = parts[1:]
    return " ".join(p.capitalize() for p in parts) or stem


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify promo image set and build index files.")
    parser.add_argument("promo_dir", type=Path, help="Path to the project's promo directory")
    parser.add_argument("--min-count", type=int, default=10, help="Minimum required images (default: 10)")
    parser.add_argument("--min-width", type=int, default=800, help="Minimum width in px (default: 800)")
    parser.add_argument("--min-height", type=int, default=450, help="Minimum height in px (default: 450)")
    parser.add_argument("--min-bytes", type=int, default=10240, help="Minimum file size in bytes (default: 10240)")
    parser.add_argument("--write-index", action="store_true", help="Write manifest.json and README.md into promo_dir")
    args = parser.parse_args()

    promo_dir: Path = args.promo_dir
    if not promo_dir.is_dir():
        print(f"ERROR: Promo directory does not exist: {promo_dir}", file=sys.stderr)
        return 1

    images = sorted(
        p for p in promo_dir.iterdir()
        if p.is_file() and p.suffix.lower() in IMAGE_EXTS
    )

    errors: list[str] = []
    warnings: list[str] = []
    seen_hashes: dict[str, str] = {}
    records: list[dict] = []

    if len(images) < args.min_count:
        errors.append(f"Found only {len(images)} images; at least {args.min_count} are required.")

    for img in images:
        size_bytes = img.stat().st_size
        sha = hashlib.sha256(img.read_bytes()).hexdigest()
        dims = get_image_size(img)

        if sha in seen_hashes:
            errors.append(f"Duplicate image content: {img.name} matches {seen_hashes[sha]}")
        else:
            seen_hashes[sha] = img.name

        if dims is None:
            errors.append(f"Unreadable or corrupt image header: {img.name}")
            w, h = 0, 0
        else:
            w, h = dims
            long_edge, short_edge = max(w, h), min(w, h)
            if long_edge < args.min_width or short_edge < args.min_height:
                warnings.append(f"Low resolution ({w}x{h}): {img.name}")

        if size_bytes < args.min_bytes:
            warnings.append(f"Suspiciously small file ({size_bytes} bytes, possibly blank): {img.name}")

        records.append({
            "file": img.name,
            "title": pretty_title(img.stem),
            "width": w,
            "height": h,
            "bytes": size_bytes,
            "sha256": sha[:12],
        })

    print(f"Promo directory: {promo_dir.resolve()}")
    print(f"Images found:    {len(images)} (minimum required: {args.min_count})")
    for r in records:
        print(f"  - {r['file']} ({r['width']}x{r['height']}, {r['bytes'] // 1024} KB)")

    if warnings:
        print("\nWARNINGS:")
        for w in warnings:
            print(f"  [!] {w}")

    if errors:
        print("\nERRORS:")
        for e in errors:
            print(f"  [x] {e}")

    if args.write_index and records:
        manifest = {
            "generatedAt": datetime.now(timezone.utc).isoformat(),
            "count": len(records),
            "images": records,
        }
        (promo_dir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

        lines = [
            "# Promotional Imagery",
            "",
            f"_{len(records)} promotional captures generated via `promo-imagery-bot`._",
            "",
        ]
        for r in records:
            lines.append(f"## {r['title']} (`{r['file']}` — {r['width']}x{r['height']})")
            lines.append("")
            lines.append(f"![{r['title']}](./{r['file']})")
            lines.append("")
        (promo_dir / "README.md").write_text("\n".join(lines), encoding="utf-8")
        print(f"\nWrote {promo_dir / 'manifest.json'} and {promo_dir / 'README.md'}")

    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
