#!/usr/bin/env python3
"""Generate assets/banner.png (README) and assets/social-preview.png (repo social card)
from metadata/solutions.json using PIL."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
METADATA = ROOT / "metadata" / "solutions.json"
OUT = ROOT / "assets"

BG = "#0d1117"
FG = "#e6edf3"
MUTED = "#8b949e"
ACCENT = "#ffa116"
EASY = "#00b8a3"
MEDIUM = "#ffc01e"
HARD = "#ff375f"

FONT_DIR = Path("C:/Windows/Fonts")


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    name = "segoeuib.ttf" if bold else "segoeui.ttf"
    path = FONT_DIR / name
    if not path.exists():
        path = FONT_DIR / "segoeui.ttf"
    return ImageFont.truetype(str(path), size)


def center_text(draw: ImageDraw.ImageDraw, y: int, text: str, f, fill: str, width: int) -> None:
    w = draw.textlength(text, font=f)
    draw.text(((width - w) / 2, y), text, font=f, fill=fill)


def stats_line(draw, entries, width, y, size=30):
    counts = Counter(e.get("difficulty") or "Unknown" for e in entries)
    total = len(entries)
    f_num = font(size, bold=True)
    f_lbl = font(size)
    parts = [
        (str(total), FG, "solutions"),
        (str(counts.get("Easy", 0)), EASY, "Easy"),
        (str(counts.get("Medium", 0)), MEDIUM, "Medium"),
        (str(counts.get("Hard", 0)), HARD, "Hard"),
        ("SQL 50", ACCENT, "complete"),
    ]
    texts = []
    for value, color, label in parts:
        texts.append((value, color, f" {label}"))
    gap = 34
    widths = [draw.textlength(v, font=f_num) + draw.textlength(l, font=f_lbl) for v, _, l in texts]
    total_w = sum(widths) + gap * (len(texts) - 1)
    x = (width - total_w) / 2
    for (value, color, label), w in zip(texts, widths):
        draw.text((x, y), value, font=f_num, fill=color)
        x += draw.textlength(value, font=f_num)
        draw.text((x, y), label, font=f_lbl, fill=MUTED)
        x += draw.textlength(label, font=f_lbl) + gap


def make(size: tuple[int, int], entries) -> Image.Image:
    width, height = size
    img = Image.new("RGB", size, BG)
    draw = ImageDraw.Draw(img)

    draw.rectangle([0, 0, width, 8], fill=ACCENT)
    draw.rectangle([0, height - 8, width, height], fill=ACCENT)

    center_text(draw, height * 0.16, "LeetCode Solutions", font(int(height * 0.16), bold=True), FG, width)
    center_text(
        draw,
        height * 0.36,
        "Accepted solutions portfolio — SQL, Pandas and C++",
        font(int(height * 0.052)),
        MUTED,
        width,
    )
    stats_line(draw, entries, width, height * 0.52, size=int(height * 0.058))
    center_text(
        draw,
        height * 0.76,
        "André Queiroz · UTFPR · github.com/777SevenSeven/Leetcode-Solutions",
        font(int(height * 0.045)),
        MUTED,
        width,
    )
    return img


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    entries = json.loads(METADATA.read_text(encoding="utf-8"))
    make((1200, 340), entries).save(OUT / "banner.png")
    make((1280, 640), entries).save(OUT / "social-preview.png")
    print("Gerados assets/banner.png e assets/social-preview.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
