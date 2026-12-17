# LeetCode SQL 50

Plano de estudos de SQL concluído, cobrindo tópicos fundamentais de consultas relacionais.

## Progresso por categoria

| Categoria | Concluídos | Progresso | Status |
| :--- | :---: | :---: | :---: |
| **Select** | `5/5` | `██████████` 100% | ✅ Concluído |
| **Basic Joins** | `9/9` | `██████████` 100% | ✅ Concluído |
| **Basic Aggregate Functions** | `8/8` | `██████████` 100% | ✅ Concluído |
| **Sorting and Grouping** | `7/7` | `██████████` 100% | ✅ Concluído |
| **Advanced Select and Joins** | `7/7` | `██████████` 100% | ✅ Concluído |
| **Subqueries** | `7/7` | `██████████` 100% | ✅ Concluído |
| **Advanced String Functions / Regex / Clause** | `7/7` | `██████████` 100% | ✅ Concluído |
| **Total** | **50/50** | `██████████` 100% | ✅ Concluído |

As soluções ficam em [`LeetCode/SQL/`](../LeetCode/SQL/), organizadas por dificuldade.

## Teste local com MySQL

As soluções SQL usam MySQL 8.0+. Para testar localmente via Docker:

```bash
# Iniciar instância do MySQL
docker run --name leetcode-mysql -e MYSQL_ROOT_PASSWORD=secret -e MYSQL_DATABASE=leetcode -p 3306:3306 -d mysql:8.0

# Executar uma consulta
docker exec -i leetcode-mysql mysql -uroot -psecret leetcode < LeetCode/SQL/Easy/0584-find-customer-referee/0584-find-customer-referee.sql
```
