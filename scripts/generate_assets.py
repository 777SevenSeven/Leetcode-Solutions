#!/usr/bin/env python3
"""Generate SVG charts in assets/charts/ from metadata/solutions.json.

Charts are regenerated from data so visuals never drift from the numbers (VAD-011).
"""

from __future__ import annotations

import json
from collections import Counter
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
METADATA = ROOT / "metadata" / "solutions.json"
OUT = ROOT / "assets" / "charts"

WIDTH = 680
ROW_H = 46
PAD_TOP = 16
PAD_BOTTOM = 16
LABEL_W = 170
BAR_X = LABEL_W + 12
BAR_MAX_W = WIDTH - BAR_X - 70

DIFFICULTY_COLORS = {"Easy": "#00b8a3", "Medium": "#ffc01e", "Hard": "#ff375f", "Unknown": "#8b949e"}
LANGUAGE_COLORS = {"MySQL": "#00758f", "Pandas": "#e0a800", "C++": "#00599c", "Python": "#3572A5"}


def load() -> list[dict]:
    return json.loads(METADATA.read_text(encoding="utf-8"))


def bar_chart(rows: list[tuple[str, int, str]], max_value: int) -> str:
    height = PAD_TOP + len(rows) * ROW_H + PAD_BOTTOM
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" '
        f'viewBox="0 0 {WIDTH} {height}" role="img">',
        f'<rect width="{WIDTH}" height="{height}" fill="#f6f8fa" rx="10" stroke="#d0d7de"/>',
    ]
    for idx, (label, value, color) in enumerate(rows):
        y = PAD_TOP + idx * ROW_H
        bar_w = max(2, round(value / max_value * BAR_MAX_W)) if max_value else 0
        parts += [
            f'<text x="{LABEL_W}" y="{y + 26}" text-anchor="end" fill="#1f2328" '
            f'font-family="Segoe UI, Helvetica, Arial, sans-serif" font-size="15">{escape(label)}</text>',
            f'<rect x="{BAR_X}" y="{y + 8}" width="{BAR_MAX_W}" height="22" rx="5" fill="#eaeef2" stroke="#d0d7de"/>',
            f'<rect x="{BAR_X}" y="{y + 8}" width="{bar_w}" height="22" rx="5" fill="{color}"/>',
            f'<text x="{BAR_X + bar_w + 10}" y="{y + 26}" fill="#1f2328" '
            f'font-family="Segoe UI, Helvetica, Arial, sans-serif" font-size="15" font-weight="600">{value}</text>',
        ]
    parts.append("</svg>")
    return "\n".join(parts)


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    entries = load()
    total = len(entries)

    diff_counts = Counter(e.get("difficulty") or "Unknown" for e in entries)
    diff_order = ["Easy", "Medium", "Hard"]
    diff_rows = [
        (f"{name} ({diff_counts.get(name, 0)})", diff_counts.get(name, 0), DIFFICULTY_COLORS[name])
        for name in diff_order
    ]
    (OUT / "difficulty.svg").write_text(
        bar_chart(diff_rows, max(diff_counts.values())), encoding="utf-8"
    )

    lang_titles = {"MySQL": "SQL (MySQL)", "Pandas": "Pandas", "C++": "CPP (C++)", "Python": "Python"}
    lang_counts = Counter(e.get("language") or "Unknown" for e in entries)
    preferred = ["MySQL", "Pandas", "C++", "Python"]
    lang_names = [n for n in preferred if n in lang_counts] + sorted(
        n for n in lang_counts if n not in preferred
    )
    lang_rows = [
        (lang_titles.get(name, name), lang_counts[name], LANGUAGE_COLORS.get(name, "#8b949e"))
        for name in lang_names
    ]
    (OUT / "languages.svg").write_text(
        bar_chart(lang_rows, max(lang_counts.values())), encoding="utf-8"
    )

    print(f"Charts gerados em {OUT} ({total} soluções)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
