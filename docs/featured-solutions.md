# Featured Solutions — Technical Walkthroughs

Deep dives into five representative solutions: the Hard SQL capstone, two Medium SQL patterns, the Pandas method-chaining case, and the C++ sorting solution. For each: the problem, the approach, the concepts exercised, and complexity.

---

## 1. Department Top Three Salaries

`LeetCode/SQL/Hard/0185-department-top-three-salaries/` · SQL · Hard

**Problem.** For every department, return the employees with the three highest salaries — including ties, so a department can return more than three rows when salaries repeat.

**Approach.** A derived table decorates each employee row with `DENSE_RANK() OVER (PARTITION BY departmentId ORDER BY salary DESC)`. `DENSE_RANK` (not `ROW_NUMBER`) is the key choice: equal salaries share a rank, so ties are all kept as long as the rank stays ≤ 3. Joining `Department` restores the department name and `WHERE rnk <= 3` filters the result.

**Concepts.** Window functions, `PARTITION BY` per-group ranking, `DENSE_RANK` vs `ROW_NUMBER` semantics, derived tables, join after window evaluation.

**Complexity.** Window sort: **O(N log N)** per partition. Join + filter: **O(N)**. Space: **O(N)** for the decorated result set.

---

## 2. Immediate Food Delivery II

`LeetCode/SQL/Medium/1174-immediate-food-delivery-ii/` · SQL · Medium

**Problem.** Each customer may order food multiple times; an order is *immediate* when the preferred delivery date equals the order date. Find the percentage of immediate orders among each customer's **first** order, rounded to 2 decimals.

**Approach.** Two steps compressed into one query: a grouped subquery computes `MIN(order_date)` per `customer_id` (the first order), and a row-constructor `IN` — `(customer_id, order_date) IN (...)` — keeps only those rows. In MySQL a boolean expression is `1`/`0`, so `AVG(order_date = customer_pref_delivery_date) * 100` directly yields the percentage; `ROUND(..., 2)` formats it.

**Concepts.** `GROUP BY` + `MIN` for first-occurrence selection, composite `IN` predicates, boolean-as-integer aggregation, `ROUND` for output formatting.

**Complexity.** Subquery aggregation + scan: **O(N log N)**. Space: **O(C)** where C = number of customers.

---

## 3. Tree Node

`LeetCode/SQL/Medium/0608-tree-node/` · SQL · Medium

**Problem.** Given a `Tree` table where each row is a node with an optional parent (`p_id`), classify every node as `Root` (no parent), `Inner` (has children), or `Leaf` (no children).

**Approach.** A single `CASE` expression classifies each row: `p_id IS NULL` → `Root`; membership in the set of all parent ids (`id IN (SELECT p_id FROM Tree WHERE p_id IS NOT NULL)`) → `Inner`; everything else → `Leaf`. The `IS NOT NULL` guard inside the subquery prevents a `NULL` parent id from polluting the membership set.

**Concepts.** `CASE WHEN` conditional columns, set-membership subqueries, adjacency-list tree modeling, NULL-safe filtering.

**Complexity.** One scan plus one subquery materialization: **O(N)** time, **O(N)** space.

---

## 4. Method Chaining

`LeetCode/Pandas/Easy/2891-method-chaining/` · Pandas · Easy

**Problem.** Return the names of animals heavier than 100, ordered by weight descending — as a Pandas exercise in fluent `DataFrame` operations.

**Approach.** One chained expression does the whole job: boolean mask `animals[animals["weight"] > 100]` filters rows, `.sort_values("weight", ascending=False)` orders them, and `[["name"]]` projects the final column. No intermediate variable holds a partial DataFrame, which is both the idiomatic Pandas style and avoids unnecessary copies.

**Concepts.** Boolean indexing, `sort_values`, column projection, method chaining, avoiding intermediate DataFrame materialization.

**Complexity.** Filter + projection are **O(N)**; the sort dominates at **O(N log N)**. Space: **O(N)** for the result frame.

---

## 5. Can Make Arithmetic Progression From Sequence

`LeetCode/CPP/Easy/1502-can-make-arithmetic-progression-from-sequence/` · C++ · Easy

**Problem.** Given an array, determine whether it can be rearranged into an arithmetic progression — equivalently, whether the sorted array has a constant gap between consecutive elements.

**Approach.** `std::sort` first, then a single pass compares `a[i] - a[i-1]` against the gap of the first pair. The moment any adjacent difference differs, the answer is `false`; reaching the end means `true`. Sorting turns a permutation problem into an adjacency-invariant check.

**Concepts.** Sorting as problem reduction, constant-difference invariant, early-exit validation, `std::sort` on `vector<int>`.

**Complexity.** Sort: **O(N log N)**. Validation pass: **O(N)**. Extra space: **O(1)** (introsort in-place; `std::sort` may use O(log N) stack).
