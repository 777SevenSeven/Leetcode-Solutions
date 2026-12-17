# Changelog

Todas as mudanças notáveis neste catálogo são documentadas aqui.

## [Unreleased]

### Changed

- Reorganizadas as soluções em `LeetCode/<Linguagem>/<Dificuldade>/<problema>/`.
- Removidas pastas duplicadas da raiz e o `stats.json` interno do LeetHub.
- Adicionado `metadata/solutions.json` como fonte de verdade e `docs/catalog.md` gerado.
- README raiz reescrito no modelo de catálogo do README Engineering Standard.
- READMEs bilíngues (`README.md` em inglês e `README.pt-BR.md` em português) com badges, navegação, estatísticas e índice completo de soluções.
- Adicionado `scripts/generate_readmes.py` para gerar os dois READMEs a partir de `metadata/solutions.json`.
- Adicionada a solução **1174 - Immediate Food Delivery II**, completando o plano oficial **LeetCode SQL 50 (50/50)**.
- Corrigida a categoria de **1141 - User Activity for the Past 30 Days I** para `Sorting and Grouping` (categoria oficial do SQL 50).
- Padronizados 20 READMEs de problema no formato curado (enunciado em Markdown, abordagem, complexidade e código embedado) via `scripts/generate_solution_readmes.py`.
- Preenchidos abordagem, complexidade e categoria das soluções importadas em `metadata/solutions.json`.
- Adicionados gráficos SVG gerados a partir dos metadados (`assets/charts/`, `scripts/generate_assets.py`).
- Adicionado `docs/featured-solutions.md` com 5 walkthroughs técnicos e seção **Featured Solutions** apontando para eles.
- Adicionados `assets/banner.png` e `assets/social-preview.png` gerados por `scripts/generate_banner.py`.
