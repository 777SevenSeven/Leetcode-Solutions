#!/usr/bin/env python3
"""Generate docs/catalog.md from metadata/solutions.json."""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
METADATA = ROOT / "metadata" / "solutions.json"
OUTPUT = ROOT / "docs" / "catalog.md"

LANGUAGE_ORDER = ["MySQL", "Pandas", "Python", "C++"]
LANGUAGE_TITLES = {
    "MySQL": "SQL (MySQL)",
    "Pandas": "Pandas",
    "Python": "Python",
    "C++": "CPP (C++)",
}
DIFFICULTY_ORDER = ["Easy", "Medium", "Hard", "Unknown"]


def load_entries() -> list[dict]:
    return json.loads(METADATA.read_text(encoding="utf-8"))


def link(path: str, label: str) -> str:
    return f"[{label}](../{path})"


def problem_link(entry: dict) -> str:
    title = entry.get("title") or entry.get("slug") or entry.get("folder")
    url = entry.get("url")
    return f"[{title}]({url})" if url else title


def render(entries: list[dict]) -> str:
    by_language: dict[str, dict[str, list[dict]]] = defaultdict(lambda: defaultdict(list))
    for entry in entries:
        language = entry.get("language") or "Unknown"
        difficulty = entry.get("difficulty") or "Unknown"
        by_language[language][difficulty].append(entry)

    lines = [
        "# Catálogo de soluções",
        "",
        "> Índice gerado automaticamente a partir de `metadata/solutions.json`.",
        "> Não edite este arquivo manualmente; use `scripts/generate_catalog.py`.",
        "",
        "## Resumo",
        "",
        "| Linguagem | Easy | Medium | Hard | Total |",
        "|---|---:|---:|---:|---:|",
    ]

    languages = [lang for lang in LANGUAGE_ORDER if lang in by_language]
    languages += sorted(lang for lang in by_language if lang not in LANGUAGE_ORDER)

    totals = {"Easy": 0, "Medium": 0, "Hard": 0, "Unknown": 0}
    for language in languages:
        difficulties = by_language[language]
        counts = {name: len(difficulties.get(name, [])) for name in DIFFICULTY_ORDER}
        total = sum(counts.values())
        for name in totals:
            totals[name] += counts.get(name, 0)
        title = LANGUAGE_TITLES.get(language, language)
        lines.append(
            f"| {title} | {counts['Easy']} | {counts['Medium']} | {counts['Hard']} | {total} |"
        )

    total_entries = len(entries)
    lines += [
        f"| **Total** | **{totals['Easy']}** | **{totals['Medium']}** | **{totals['Hard']}** | **{total_entries}** |",
        "",
        "## Soluções",
        "",
    ]

    for language in languages:
        title = LANGUAGE_TITLES.get(language, language)
        lines += [f"## {title}", ""]
        difficulties = by_language[language]
        for difficulty in DIFFICULTY_ORDER:
            items = difficulties.get(difficulty, [])
            if not items:
                continue
            lines += [f"### {difficulty}", ""]
            lines += [
                "| ID | Problema | Categoria | Tempo | Espaço | Solução | Docs |",
                "|---:|---|---|---|---|---|---|",
            ]
            for entry in sorted(items, key=lambda item: int(item.get("id") or 0)):
                category = entry.get("category") or "—"
                time_complexity = entry.get("time_complexity") or "—"
                space_complexity = entry.get("space_complexity") or "—"
                solution = link(entry["solution_path"], "código")
                docs = link(entry["readme_path"], "README")
                lines.append(
                    f"| `{entry.get('id', '')}` | {problem_link(entry)} | {category} | "
                    f"`{time_complexity}` | `{space_complexity}` | {solution} | {docs} |"
                )
            lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Fail if docs/catalog.md is stale")
    args = parser.parse_args()

    content = render(load_entries())
    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_text(encoding="utf-8") != content:
            print("docs/catalog.md está desatualizado. Rode: python scripts/generate_catalog.py")
            return 1
        print("docs/catalog.md está atualizado.")
        return 0

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(content, encoding="utf-8")
    print(f"Gerado {OUTPUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
