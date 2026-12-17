# 2884 - Modify Columns

- **Platform:** LeetCode
- **Difficulty:** Easy
- **Language:** Pandas
- **Category:** Pandas
- **Status:** Accepted
- **Original Problem:** [https://leetcode.com/problems/modify-columns](https://leetcode.com/problems/modify-columns)

## Problem Statement

```text
DataFrame employees
+-------------+--------+
| Column Name | Type   |
+-------------+--------+
| name        | object |
| salary      | int    |
+-------------+--------+
```

A company intends to give its employees a pay rise.

Write a solution to **modify** the `salary` column by multiplying each salary by 2.

The result format is in the following example.

Example 1:

```text
Input:
DataFrame employees
+---------+--------+
| name    | salary |
+---------+--------+
| Jack    | 19666  |
| Piper   | 74754  |
| Mia     | 62509  |
| Ulysses | 54866  |
+---------+--------+
Output:
+---------+--------+
| name    | salary |
+---------+--------+
| Jack    | 39332  |
| Piper   | 149508 |
| Mia     | 125018 |
| Ulysses | 109732 |
+---------+--------+
Explanation:
Every salary has been doubled.
```

## Approach & Key Insights

In-place column update `df['salary'] *= 2` doubles every salary.

## Complexity Analysis

- **Time Complexity:** `O(N)`
- **Space Complexity:** `O(N)`

## Solution

The complete Python/Pandas solution is available in [`2884-modify-columns.py`](./2884-modify-columns.py).

```python
import pandas as pd

def modifySalaryColumn(employees: pd.DataFrame) -> pd.DataFrame:
    employees["salary"] *= 2
    return employees
```
