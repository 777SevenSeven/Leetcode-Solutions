# 2883 - Drop Missing Data

- **Platform:** LeetCode
- **Difficulty:** Easy
- **Language:** Pandas
- **Category:** Pandas
- **Status:** Accepted
- **Original Problem:** [https://leetcode.com/problems/drop-missing-data](https://leetcode.com/problems/drop-missing-data)

## Problem Statement

```text
DataFrame students
+-------------+--------+
| Column Name | Type   |
+-------------+--------+
| student_id  | int    |
| name        | object |
| age         | int    |
+-------------+--------+
```

There are some rows having missing values in the `name` column.

Write a solution to remove the rows with missing values.

The result format is in the following example.

Example 1:

```text
Input:
+------------+---------+-----+
| student_id | name    | age |
+------------+---------+-----+
| 32         | Piper   | 5   |
| 217        | None    | 19  |
| 779        | Georgia | 20  |
| 849        | Willow  | 14  |
+------------+---------+-----+
Output:
+------------+---------+-----+
| student_id | name    | age |
+------------+---------+-----+
| 32         | Piper   | 5   |
| 779        | Georgia | 20  |
| 849        | Willow  | 14  |
+------------+---------+-----+
Explanation:
Student with id 217 havs empty value in the name column, so it will be removed.
```

## Approach & Key Insights

`df.dropna(subset=['name'])` removes rows where `name` is missing.

## Complexity Analysis

- **Time Complexity:** `O(N)`
- **Space Complexity:** `O(N)`

## Solution

The complete Python/Pandas solution is available in [`2883-drop-missing-data.py`](./2883-drop-missing-data.py).

```python
import pandas as pd

def dropMissingData(students: pd.DataFrame) -> pd.DataFrame:
    return students.dropna(subset=['name'])
```
