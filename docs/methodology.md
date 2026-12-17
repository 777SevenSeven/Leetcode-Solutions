# Metodologia

## Objetivo

Manter um catálogo navegável de soluções aceitas no LeetCode, sem depender de commits automáticos de extensões de navegador.

## Organização

```text
LeetCode/
└── <Linguagem>/<Dificuldade>/<NNNN-slug>/
    ├── <NNNN-slug>.<ext>   # código submetido
    └── README.md           # ficha técnica da solução
```

- `NNNN` é o identificador do problema com 4 dígitos.
- `slug` é o `titleSlug` do LeetCode em kebab-case.
- Linguagens e dificuldades seguem os nomes usados no LeetCode (`Easy`, `Medium`, `Hard`).

## Fonte de verdade

`metadata/solutions.json` guarda os metadados de cada solução:

| Campo | Uso |
|---|---|
| `id`, `title`, `slug`, `url` | Identificação e link para o problema |
| `difficulty`, `language`, `category` | Classificação |
| `solution_path`, `readme_path` | Localização dos arquivos |
| `time_complexity`, `space_complexity`, `approach` | Explicação técnica |
| `status`, `platform` | Rastreabilidade da submissão |

## Índice gerado

`docs/catalog.md` é gerado a partir de `metadata/solutions.json` por `scripts/generate_catalog.py`. Não edite o catálogo manualmente; altere os metadados e regenere.

## Limitações

- O catálogo cobre apenas problemas efetivamente resolvidos e registrados.
- Complexidade e abordagem podem estar ausentes em soluções importadas automaticamente; revise antes de tratar como referência.
