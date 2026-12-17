# 2886 - Change Data Type

- **Platform:** LeetCode
- **Difficulty:** Easy
- **Language:** Pandas
- **Category:** Pandas
- **Status:** Accepted
- **Original Problem:** [https://leetcode.com/problems/change-data-type](https://leetcode.com/problems/change-data-type)

## Problem Statement

```text
DataFrame students
+-------------+--------+
| Column Name | Type   |
+-------------+--------+
| student_id  | int    |
| name        | object |
| age         | int    |
| grade       | float  |
+-------------+--------+
```

Write a solution to correct the errors:

The `grade` column is stored as floats, convert it to integers.

The result format is in the following example.

```text
Example 1:
Input:
DataFrame students:
+------------+------+-----+-------+
| student_id | name | age | grade |
+------------+------+-----+-------+
| 1          | Ava  | 6   | 73.0  |
| 2          | Kate | 15  | 87.0  |
+------------+------+-----+-------+
Output:
+------------+------+-----+-------+
| student_id | name | age | grade |
+------------+------+-----+-------+
| 1          | Ava  | 6   | 73    |
| 2          | Kate | 15  | 87    |
+------------+------+-----+-------+
Explanation:
The data types of the column grade is converted to int.
```

## Approach & Key Insights

`df['grade'].astype(int)` converts the column to `int` dtype.

## Complexity Analysis

- **Time Complexity:** `O(N)`
- **Space Complexity:** `O(N)`

## Solution

The complete Python/Pandas solution is available in [`2886-change-data-type.py`](./2886-change-data-type.py).

```python
import pandas as pd

def changeDatatype(students: pd.DataFrame) -> pd.DataFrame:
    students["grade"] = students["grade"].astype(int)
    return students
```
