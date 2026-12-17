# Contribuição

Este é um catálogo pessoal de soluções aceitas no LeetCode. O foco é manter o conteúdo consistente, navegável e verificável.

## Como adicionar uma solução

1. Crie a pasta em `LeetCode/<Linguagem>/<Dificuldade>/<NNNN-slug>/`.
   - Linguagens atuais: `SQL`, `Pandas`, `Python`, `CPP`.
   - Dificuldades: `Easy`, `Medium`, `Hard`.
2. Adicione o arquivo de solução com o mesmo nome da pasta + extensão.
3. Adicione um `README.md` na pasta com enunciado, link original, abordagem e complexidade.
4. Registre a solução em `metadata/solutions.json`.
5. Regenere o índice e os READMEs:

```bash
python scripts/generate_catalog.py
python scripts/generate_readmes.py
python scripts/generate_assets.py
python scripts/generate_banner.py
python scripts/generate_solution_readmes.py
```

## Regras

- Só entram soluções com status **Accepted** no LeetCode.
- Não publique dados pessoais, tokens ou credenciais.
- Mantenha `metadata/solutions.json` como fonte de verdade para o catálogo.
- Não edite `docs/catalog.md`, `README.md` ou `README.pt-BR.md` manualmente; eles são gerados.
- READMEs de problema seguem o template curado (enunciado, abordagem, complexidade, solução). `scripts/generate_solution_readmes.py` só reescreve os que ainda estão no formato bruto do LeetHub.

## Validação local

```bash
python scripts/generate_catalog.py --check
python scripts/generate_readmes.py
```
