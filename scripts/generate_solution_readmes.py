#!/usr/bin/env python3
"""Regenerate LeetHub-style per-problem READMEs into the curated template.

Only rewrites READMEs that still contain the raw LeetHub marker
(`Ver enunciado completo`). Safe to re-run: curated READMEs are untouched.
"""

from __future__ import annotations

import html as html_lib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
METADATA = ROOT / "metadata" / "solutions.json"
RAW_MARKER = "Ver enunciado completo"

LANGUAGE_LABELS = {
    "MySQL": "MySQL (SQL)",
    "Pandas": "Pandas",
    "C++": "C++",
    "Python": "Python",
}
CODE_LANGUAGES = {"sql": "sql", "py": "python", "cpp": "cpp", "java": "java", "js": "javascript"}


def load() -> list[dict]:
    return json.loads(METADATA.read_text(encoding="utf-8"))


def html_to_markdown(fragment: str) -> str:
    def pre_block(match: re.Match) -> str:
        inner = re.sub(r"<[^>]+>", "", match.group(1))
        inner = html_lib.unescape(inner).replace("\xa0", " ")
        inner = "\n".join(line.rstrip() for line in inner.strip("\n").splitlines())
        return f"\n```text\n{inner}\n```\n"

    text = re.sub(r"<pre>(.*?)</pre>", pre_block, fragment, flags=re.S | re.I)
    text = re.sub(r"<code>(.*?)</code>", r"`\1`", text, flags=re.S | re.I)
    text = re.sub(r"<strong>(.*?)</strong>", r"**\1**", text, flags=re.S | re.I)
    text = re.sub(r"<em>(.*?)</em>", r"*\1*", text, flags=re.S | re.I)
    text = re.sub(r"<b>(.*?)</b>", r"**\1**", text, flags=re.S | re.I)
    text = re.sub(r"</p>\s*<p[^>]*>", "\n\n", text, flags=re.I)
    text = re.sub(r"<p[^>]*>", "", text, flags=re.I)
    text = re.sub(r"</p>", "\n\n", text, flags=re.I)
    text = re.sub(r"<br\s*/?>", "\n", text, flags=re.I)
    text = re.sub(r"<[^>]+>", "", text)
    text = html_lib.unescape(text).replace("\xa0", " ")
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def extract_statement(readme: str) -> str | None:
    match = re.search(
        r"<summary>\s*Ver enunciado completo\s*</summary>(.*?)</details>",
        readme,
        flags=re.S | re.I,
    )
    if not match:
        return None
    return html_to_markdown(match.group(1))


def render(entry: dict, statement: str, code: str) -> str:
    filename = Path(entry["solution_path"]).name
    ext = filename.rsplit(".", 1)[-1].lower()
    fence = CODE_LANGUAGES.get(ext, ext)
    language = LANGUAGE_LABELS.get(entry.get("language") or "", entry.get("language") or "—")
    category = entry.get("category") or "—"
    approach = entry.get("approach") or "See the accepted implementation in the solution file."
    time_c = entry.get("time_complexity") or "—"
    space_c = entry.get("space_complexity") or "—"
    noun = {"MySQL": "SQL query", "Pandas": "Python/Pandas", "C++": "C++", "Python": "Python"}.get(
        entry.get("language"), "solution"
    )
    return f"""# {entry['id']} - {entry['title']}

- **Platform:** LeetCode
- **Difficulty:** {entry.get('difficulty', '—')}
- **Language:** {language}
- **Category:** {category}
- **Status:** {entry.get('status', 'Accepted')}
- **Original Problem:** [{entry.get('url')}]({entry.get('url')})

## Problem Statement

{statement}

## Approach & Key Insights

{approach}

## Complexity Analysis

- **Time Complexity:** `{time_c}`
- **Space Complexity:** `{space_c}`

## Solution

The complete {noun} solution is available in [`{filename}`](./{filename}).

```{fence}
{code.strip()}
```
"""


def main() -> int:
    rewritten = 0
    skipped = 0
    for entry in load():
        readme_path = ROOT / entry["readme_path"]
        current = readme_path.read_text(encoding="utf-8")
        if RAW_MARKER not in current:
            skipped += 1
            continue
        statement = extract_statement(current)
        if statement is None:
            print(f"!! could not extract statement: {entry['folder']}")
            continue
        code = (ROOT / entry["solution_path"]).read_text(encoding="utf-8")
        readme_path.write_text(render(entry, statement, code), encoding="utf-8")
        rewritten += 1
        print(f"OK {entry['folder']}")
    print(f"\n{rewritten} READMEs padronizados, {skipped} já estavam no formato curado.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
