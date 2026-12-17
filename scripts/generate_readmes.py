#!/usr/bin/env python3
"""Generate README.md (English) and README.pt-BR.md from metadata/solutions.json."""

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
METADATA = ROOT / "metadata" / "solutions.json"

LANGUAGE_ORDER = ["MySQL", "Pandas", "C++", "Python"]
LANGUAGE_TITLES = {
    "MySQL": "SQL (MySQL)",
    "Pandas": "Pandas",
    "C++": "CPP (C++)",
    "Python": "Python",
}
LANGUAGE_FOLDERS = {
    "MySQL": "LeetCode/SQL/",
    "Pandas": "LeetCode/Pandas/",
    "C++": "LeetCode/CPP/",
    "Python": "LeetCode/Python/",
}
DIFFICULTY_ORDER = ["Easy", "Medium", "Hard", "Unknown"]
FEATURED = [
    ("0185-department-top-three-salaries", "1-department-top-three-salaries"),
    ("1174-immediate-food-delivery-ii", "2-immediate-food-delivery-ii"),
    ("0608-tree-node", "3-tree-node"),
    ("2891-method-chaining", "4-method-chaining"),
    ("1502-can-make-arithmetic-progression-from-sequence", "5-can-make-arithmetic-progression-from-sequence"),
]
FEATURED_LANG_SHORT = {"MySQL": "SQL", "Pandas": "Pandas", "C++": "C++", "Python": "Python"}

CONCEPTS = {
    "en": (
        "- **SQL**: `SELECT`, joins, aggregates, grouping/sorting, subqueries, window functions (`DENSE_RANK`), string/regex functions\n"
        "- **Pandas**: `DataFrame` creation, selection, filtering, missing/duplicate handling, reshaping (`concat`, `pivot`, `melt`), method chaining\n"
        "- **C++**: sorting, vectors, in-place validation, arithmetic progression checks"
    ),
    "pt": (
        "- **SQL**: `SELECT`, joins, agregações, agrupamento/ordenação, subqueries, window functions (`DENSE_RANK`), funções de string/regex\n"
        "- **Pandas**: criação de `DataFrame`, seleção, filtragem, tratamento de nulos/duplicados, reshaping (`concat`, `pivot`, `melt`), method chaining\n"
        "- **C++**: ordenação, vetores, validação in-place, verificação de progressão aritmética"
    ),
}

METHODOLOGY = {
    "en": (
        "Solutions are grouped under `LeetCode/<Language>/<Difficulty>/<NNNN-slug>/`. "
        "`metadata/solutions.json` is the source of truth; `docs/catalog.md` and this README are generated from it. "
        "Only problems with an **Accepted** submission are cataloged. Complexity and approach may be incomplete for imported entries. "
        "See [`docs/methodology.md`](docs/methodology.md) and [`docs/sql50.md`](docs/sql50.md)."
    ),
    "pt": (
        "As soluções ficam em `LeetCode/<Linguagem>/<Dificuldade>/<NNNN-slug>/`. "
        "`metadata/solutions.json` é a fonte de verdade; `docs/catalog.md` e este README são gerados a partir dele. "
        "Somente problemas com submissão **Accepted** entram no catálogo. Complexidade e abordagem podem estar incompletas em entradas importadas. "
        "Veja [`docs/methodology.md`](docs/methodology.md) e [`docs/sql50.md`](docs/sql50.md)."
    ),
}

STR = {
    "en": {
        "author": "**André Queiroz** · Computer Engineering Student at **UTFPR** · [🇧🇷 Versão em Português](README.pt-BR.md)",
        "intro": "Public technical portfolio with **{total} accepted solutions** on [LeetCode](https://leetcode.com), organized by **language** and **difficulty**, with metadata in `metadata/solutions.json`.",
        "achievements": "## 🏆 LeetCode Achievements",
        "metric_head": "| Metric | Achievement | Context |",
        "metric_sep": "|:---|:---|:---|",
        "metric_names": {
            "solved": "✅ **Accepted solutions**",
            "easy": "🟢 **Easy**",
            "medium": "🟡 **Medium**",
            "hard": "🔴 **Hard**",
            "sql": "🗄️ **SQL (MySQL)**",
            "pandas": "🐼 **Pandas**",
            "cpp": "⚙️ **C++**",
        },
        "metric_ctx": {
            "solved": "Best submission per problem — all Accepted",
            "easy": "{pct} of solved problems",
            "medium": "{pct} of solved problems",
            "hard": "{pct} of solved problems",
            "sql": "Includes the completed LeetCode SQL 50 plan",
            "pandas": "DataFrame practice problems",
            "cpp": "Algorithm practice problems",
        },
        "snapshot": "Metrics snapshot as of **December 17, 2026** — source: `metadata/solutions.json`.",
        "quick_nav": "## 🧭 Quick Navigation",
        "nav_head": "| Looking for... | Section |",
        "nav_sep": "|:---|:---|",
        "nav": [
            ("🏆 Rankings, stats & achievements", "achievements"),
            ("📊 Progress by language", "progress"),
            ("🎯 Difficulty distribution", "difficulty"),
            ("💻 Languages used", "languages"),
            ("🧩 Concepts covered", "concepts"),
            ("⭐ Technical walkthroughs", "featured"),
            ("📑 All solutions index", "index"),
            ("📁 Repository layout", "structure"),
            ("🧩 Methodology & credits", "methodology"),
        ],
        "anchors": {
            "achievements": "#-leetcode-achievements",
            "progress": "#-progress-by-language",
            "difficulty": "#-difficulty-distribution",
            "languages": "#-languages-used",
            "concepts": "#-concepts-covered",
            "featured": "#-featured-solutions",
            "index": "#-solutions-index",
            "structure": "#-folder-structure",
            "methodology": "#-methodology-and-credits",
        },
        "section_names": {
            "achievements": "LeetCode Achievements",
            "progress": "Progress by Language",
            "difficulty": "Difficulty Distribution",
            "languages": "Languages Used",
            "concepts": "Concepts Covered",
            "featured": "Featured Solutions",
            "index": "Solutions Index",
            "structure": "Folder Structure",
            "methodology": "Methodology and Credits",
        },
        "progress": "## 📊 Progress by Language",
        "progress_head": "| Language | Solutions | Share | Folder |",
        "progress_sep": "|:---|---:|---:|:---|",
        "progress_total": "Total",
        "difficulty": "## 🎯 Difficulty Distribution",
        "difficulty_head": "| Difficulty | Solved | Share of total |",
        "difficulty_sep": "|:---|---:|---:|",
        "difficulty_total": "Total",
        "languages": "## 💻 Languages Used",
        "languages_head": "| Technology | Solutions | Share |",
        "languages_sep": "|:---|---:|---:|",
        "concepts": "## 🧩 Concepts Covered",
        "featured": "## ⭐ Featured Solutions",
        "featured_intro": "Five technical walkthroughs — problem, approach, concepts and complexity — in [docs/featured-solutions.md](docs/featured-solutions.md):",
        "banner_alt": "LeetCode Solutions — 70 accepted solutions, SQL 50 complete, Pandas and C++",
        "index": "## 📑 Solutions Index",
        "index_intro": "Every solution below reached **Accepted** status on LeetCode.",
        "structure": "## 📁 Folder Structure",
        "methodology": "## 🧩 Methodology and Credits",
        "cta": "## ⭐ Like what you see?",
        "cta_text": "Like what you see? If this catalog helps you prepare for technical interviews, consider giving it a star — it helps others find it too.",
        "index_head": "| ID | Problem | Difficulty | Category | Time | Space | Solution | Docs |",
        "index_sep": "|---:|---|---|---|---|---|---|---|",
        "docs_label": "README",
        "solutions_word": "solutions",
        "chart_languages_alt": "Bar chart: accepted solutions per technology — SQL (MySQL) 54, Pandas 15, C++ 1",
        "chart_difficulty_alt": "Bar chart: accepted solutions by difficulty — Easy 50, Medium 19, Hard 1",
    },
    "pt": {
        "author": "**André Queiroz** · Estudante de Engenharia de Computação na **UTFPR** · [🇺🇸 English version](README.md)",
        "intro": "Portfólio técnico público com **{total} soluções aceitas** no [LeetCode](https://leetcode.com), organizadas por **linguagem** e **dificuldade**, com metadados em `metadata/solutions.json`.",
        "achievements": "## 🏆 Conquistas no LeetCode",
        "metric_head": "| Métrica | Conquista | Contexto |",
        "metric_sep": "|:---|:---|:---|",
        "metric_names": {
            "solved": "✅ **Soluções aceitas**",
            "easy": "🟢 **Fáceis (Easy)**",
            "medium": "🟡 **Médias (Medium)**",
            "hard": "🔴 **Difíceis (Hard)**",
            "sql": "🗄️ **SQL (MySQL)**",
            "pandas": "🐼 **Pandas**",
            "cpp": "⚙️ **C++**",
        },
        "metric_ctx": {
            "solved": "Melhor submissão por problema — todas Accepted",
            "easy": "{pct} das soluções",
            "medium": "{pct} das soluções",
            "hard": "{pct} das soluções",
            "sql": "Inclui o plano LeetCode SQL 50 concluído",
            "pandas": "Problemas práticos de DataFrame",
            "cpp": "Problemas práticos de algoritmos",
        },
        "snapshot": "Snapshot das métricas em **17 de dezembro de 2026** — fonte: `metadata/solutions.json`.",
        "quick_nav": "## 🧭 Navegação Rápida",
        "nav_head": "| Procurando por... | Seção |",
        "nav_sep": "|:---|:---|",
        "nav": [
            ("🏆 Ranking, estatísticas e conquistas", "achievements"),
            ("📊 Progresso por linguagem", "progress"),
            ("🎯 Distribuição por dificuldade", "difficulty"),
            ("💻 Linguagens utilizadas", "languages"),
            ("🧩 Conceitos cobertos", "concepts"),
            ("⭐ Walkthroughs técnicos", "featured"),
            ("📑 Índice completo", "index"),
            ("📁 Estrutura do repositório", "structure"),
            ("🧩 Metodologia e créditos", "methodology"),
        ],
        "anchors": {
            "achievements": "#-conquistas-no-leetcode",
            "progress": "#-progresso-por-linguagem",
            "difficulty": "#-distribuição-por-dificuldade",
            "languages": "#-linguagens-utilizadas",
            "concepts": "#-conceitos-cobertos",
            "featured": "#-soluções-em-destaque",
            "index": "#-índice-de-soluções",
            "structure": "#-estrutura-de-pastas",
            "methodology": "#-metodologia-e-créditos",
        },
        "section_names": {
            "achievements": "Conquistas no LeetCode",
            "progress": "Progresso por Linguagem",
            "difficulty": "Distribuição por Dificuldade",
            "languages": "Linguagens Utilizadas",
            "concepts": "Conceitos Cobertos",
            "featured": "Soluções em Destaque",
            "index": "Índice de Soluções",
            "structure": "Estrutura de Pastas",
            "methodology": "Metodologia e Créditos",
        },
        "progress": "## 📊 Progresso por Linguagem",
        "progress_head": "| Linguagem | Soluções | Participação | Pasta |",
        "progress_sep": "|:---|---:|---:|:---|",
        "progress_total": "Total",
        "difficulty": "## 🎯 Distribuição por Dificuldade",
        "difficulty_head": "| Dificuldade | Resolvidas | Participação do total |",
        "difficulty_sep": "|:---|---:|---:|",
        "difficulty_total": "Total",
        "languages": "## 💻 Linguagens Utilizadas",
        "languages_head": "| Tecnologia | Soluções | Participação |",
        "languages_sep": "|:---|---:|---:|",
        "concepts": "## 🧩 Conceitos Cobertos",
        "featured": "## ⭐ Soluções em Destaque",
        "featured_intro": "Cinco walkthroughs técnicos — problema, abordagem, conceitos e complexidade — em [docs/featured-solutions.md](docs/featured-solutions.md) (em inglês):",
        "banner_alt": "LeetCode Solutions — 70 soluções aceitas, SQL 50 completo, Pandas e C++",
        "index": "## 📑 Índice de Soluções",
        "index_intro": "Todas as soluções abaixo atingiram status **Accepted** no LeetCode.",
        "structure": "## 📁 Estrutura de Pastas",
        "methodology": "## 🧩 Metodologia e Créditos",
        "cta": "## ⭐ Gostou do que viu?",
        "cta_text": "Gostou do que viu? Se este catálogo te ajuda a preparar para entrevistas técnicas, considere dar uma estrela — isso ajuda outras pessoas a encontrá-lo.",
        "index_head": "| ID | Problema | Dificuldade | Categoria | Tempo | Espaço | Solução | Docs |",
        "index_sep": "|---:|---|---|---|---|---|---|---|",
        "docs_label": "README",
        "solutions_word": "soluções",
        "chart_languages_alt": "Gráfico de barras: soluções aceitas por tecnologia — SQL (MySQL) 54, Pandas 15, C++ 1",
        "chart_difficulty_alt": "Gráfico de barras: soluções aceitas por dificuldade — Easy 50, Medium 19, Hard 1",
    },
}


def esc(value: object) -> str:
    return str(value or "—").replace("|", "\\|")


def pct(part: int, total: int) -> str:
    return f"{part / total * 100:.1f}%" if total else "0.0%"


def load() -> list[dict]:
    return json.loads(METADATA.read_text(encoding="utf-8"))


def by_language(entries: list[dict]) -> dict[str, dict[str, list[dict]]]:
    grouped: dict[str, dict[str, list[dict]]] = defaultdict(lambda: defaultdict(list))
    for entry in entries:
        grouped[entry.get("language") or "Unknown"][entry.get("difficulty") or "Unknown"].append(entry)
    return grouped


def ordered_languages(grouped: dict) -> list[str]:
    names = [name for name in LANGUAGE_ORDER if name in grouped]
    names += sorted(name for name in grouped if name not in LANGUAGE_ORDER)
    return names


def index_block(entries: list[dict], t: dict) -> str:
    grouped = by_language(entries)
    lines = []
    for language in ordered_languages(grouped):
        difficulties = grouped[language]
        total = sum(len(items) for items in difficulties.values())
        title = LANGUAGE_TITLES.get(language, language)
        lines += [
            "",
            "<details>",
            f"<summary><strong>{title} — {total} {t.get('solutions_word', 'solutions')}</strong></summary>",
            "",
        ]
        for difficulty in DIFFICULTY_ORDER:
            items = sorted(difficulties.get(difficulty, []), key=lambda item: int(item.get("id") or 0))
            if not items:
                continue
            lines += [
                f"**{difficulty}**",
                "",
                t["index_head"],
                t["index_sep"],
            ]
            for entry in items:
                problem = f"[{esc(entry.get('title') or entry.get('slug'))}]({entry.get('url')})"
                lines.append(
                    f"| `{entry.get('id', '')}` | {problem} | {entry.get('difficulty', '—')} | "
                    f"{esc(entry.get('category'))} | `{esc(entry.get('time_complexity'))}` | "
                    f"`{esc(entry.get('space_complexity'))}` | "
                    f"[{entry['solution_path'].split('/')[-1]}]({entry['solution_path']}) | "
                    f"[{t['docs_label']}]({entry['readme_path']}) |"
                )
            lines.append("")
        lines.append("</details>")
    return "\n".join(lines)


def featured_block(entries: list[dict], t: dict) -> str:
    by_folder = {entry["folder"]: entry for entry in entries}
    lines = [t["featured_intro"], ""]
    for folder, anchor in FEATURED:
        entry = by_folder.get(folder)
        if not entry:
            continue
        title = entry.get("title") or entry.get("slug")
        meta = f"{entry.get('difficulty', '—')} · {FEATURED_LANG_SHORT.get(entry.get('language'), entry.get('language', '—'))}"
        lines.append(
            f"- **[{title}]({entry.get('url')})** — {meta} — "
            f"[walkthrough](docs/featured-solutions.md#{anchor})"
        )
    return "\n".join(lines)


def render(lang: str, entries: list[dict]) -> str:
    t = STR[lang]
    total = len(entries)
    counts = {name: 0 for name in DIFFICULTY_ORDER}
    lang_counts = defaultdict(int)
    for entry in entries:
        counts[entry.get("difficulty") or "Unknown"] += 1
        lang_counts[entry.get("language") or "Unknown"] += 1

    grouped = by_language(entries)
    languages = ordered_languages(grouped)

    badges = "\n".join([
        "[![Solved](https://img.shields.io/badge/Solved-69%20Problems-blue?style=for-the-badge&logo=leetcode)](docs/catalog.md)",
        "[![Easy](https://img.shields.io/badge/Easy-50-brightgreen?style=for-the-badge)](docs/catalog.md)",
        "[![Medium](https://img.shields.io/badge/Medium-18-yellow?style=for-the-badge)](docs/catalog.md)",
        "[![Hard](https://img.shields.io/badge/Hard-1-red?style=for-the-badge)](docs/catalog.md)",
        "[![SQL 50](https://img.shields.io/badge/SQL_50-100%25_Complete-success?style=for-the-badge)](docs/sql50.md)",
        "[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)",
    ]) if lang == "en" else "\n".join([
        "[![Resolvidas](https://img.shields.io/badge/Solvidas-69%20Problemas-blue?style=for-the-badge&logo=leetcode)](docs/catalog.md)",
        "[![Fáceis](https://img.shields.io/badge/F%C3%A1ceis-50-brightgreen?style=for-the-badge)](docs/catalog.md)",
        "[![Médias](https://img.shields.io/badge/M%C3%A9dias-18-yellow?style=for-the-badge)](docs/catalog.md)",
        "[![Difíceis](https://img.shields.io/badge/Dif%C3%ADceis-1-red?style=for-the-badge)](docs/catalog.md)",
        "[![SQL 50](https://img.shields.io/badge/SQL_50-100%25_Conclu%C3%ADdo-success?style=for-the-badge)](docs/sql50.md)",
        "[![Licença](https://img.shields.io/badge/Licen%C3%A7a-MIT-green?style=for-the-badge)](LICENSE)",
    ])

    metric_keys = ["solved", "easy", "medium", "hard", "sql", "pandas", "cpp"]
    metric_values = {
        "solved": f"**{total}**",
        "easy": f"**{counts['Easy']}**",
        "medium": f"**{counts['Medium']}**",
        "hard": f"**{counts['Hard']}**",
        "sql": f"**{lang_counts.get('MySQL', 0)}**",
        "pandas": f"**{lang_counts.get('Pandas', 0)}**",
        "cpp": f"**{lang_counts.get('C++', 0)}**",
    }
    metric_ctx_values = {
        "solved": "",
        "easy": pct(counts["Easy"], total),
        "medium": pct(counts["Medium"], total),
        "hard": pct(counts["Hard"], total),
        "sql": "",
        "pandas": "",
        "cpp": "",
    }
    metric_rows = []
    for key in metric_keys:
        ctx = t["metric_ctx"][key].format(pct=metric_ctx_values[key])
        metric_rows.append(f"| {t['metric_names'][key]} | {metric_values[key]} | {ctx} |")
    metric_table = "\n".join(metric_rows)

    nav_rows = "\n".join(
        f"| {looking} | [{t['section_names'][key]}]({t['anchors'][key]}) |"
        for looking, key in t["nav"]
    )

    language_rows = []
    for language in languages:
        count = lang_counts.get(language, 0)
        title = LANGUAGE_TITLES.get(language, language)
        folder = LANGUAGE_FOLDERS.get(language, "")
        link = f"[{folder}]({folder})" if folder and (ROOT / folder.rstrip('/')).exists() else title
        language_rows.append(f"| {title} | {count} | {pct(count, total)} | {link} |")
    language_rows.append(f"| **{t['progress_total']}** | **{total}** | **100.0%** | — |")
    language_table = "\n".join(language_rows)

    difficulty_rows = "\n".join(
        f"| {name} | {counts[name]} | {pct(counts[name], total)} |"
        for name in ["Easy", "Medium", "Hard"]
    )

    return f"""# 🧠 LeetCode Solutions

{t['author']}

{t['intro'].format(total=total)}

<p align="center"><img src="assets/banner.png" alt="{t['banner_alt']}" width="100%"></p>

---

{t['achievements']}

{badges}

{t['metric_head']}
{t['metric_sep']}
{metric_table}

> *{t['snapshot']}*

---

{t['quick_nav']}

{t['nav_head']}
{t['nav_sep']}
{nav_rows}

---

{t['progress']}

<p align="center"><img src="assets/charts/languages.svg" alt="{t['chart_languages_alt']}" width="680"></p>

{t['progress_head']}
{t['progress_sep']}
{language_table}

---

{t['difficulty']}

<p align="center"><img src="assets/charts/difficulty.svg" alt="{t['chart_difficulty_alt']}" width="680"></p>

{t['difficulty_head']}
{t['difficulty_sep']}
{difficulty_rows}
| **{t['difficulty_total']}** | **{total}** | **100.0%** |

---

{t['languages']}

{t['languages_head']}
{t['languages_sep']}
| **MySQL (SQL)** | {lang_counts.get('MySQL', 0)} | {pct(lang_counts.get('MySQL', 0), total)} |
| **Pandas** | {lang_counts.get('Pandas', 0)} | {pct(lang_counts.get('Pandas', 0), total)} |
| **C++** | {lang_counts.get('C++', 0)} | {pct(lang_counts.get('C++', 0), total)} |

---

{t['concepts']}

{CONCEPTS[lang]}

---

{t['featured']}

{featured_block(entries, t)}

---

{t['index']}

{t['index_intro']}
{index_block(entries, t)}

---

{t['structure']}

```text
LeetCode/<Language>/<Difficulty>/<NNNN-slug>/
metadata/solutions.json
assets/banner.png
assets/charts/
docs/catalog.md
docs/featured-solutions.md
docs/methodology.md
docs/sql50.md
scripts/generate_catalog.py
scripts/generate_readmes.py
scripts/generate_assets.py
scripts/generate_banner.py
scripts/generate_solution_readmes.py
```

---

{t['methodology']}

{METHODOLOGY[lang]}

---

{t['cta']}

{t['cta_text']}
"""


def main() -> int:
    entries = load()
    for lang, filename in [("en", "README.md"), ("pt", "README.pt-BR.md")]:
        (ROOT / filename).write_text(render(lang, entries), encoding="utf-8")
        print(f"Gerado {filename}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
