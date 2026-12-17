# 1502 - Can Make Arithmetic Progression From Sequence

- **Platform:** LeetCode
- **Difficulty:** Easy
- **Language:** C++
- **Category:** Sorting
- **Status:** Accepted
- **Original Problem:** [https://leetcode.com/problems/can-make-arithmetic-progression-from-sequence](https://leetcode.com/problems/can-make-arithmetic-progression-from-sequence)

## Problem Statement

A sequence of numbers is called an **arithmetic progression** if the difference between any two consecutive elements is the same.

Given an array of numbers `arr`, return `true` *if the array can be rearranged to form an **arithmetic progression**. Otherwise, return* `false`.

Example 1:

```text
Input: arr = [3,5,1]
Output: true
Explanation: We can reorder the elements as [1,3,5] or [5,3,1] with differences 2 and -2 respectively, between each consecutive elements.
```

Example 2:

```text
Input: arr = [1,2,4]
Output: false
Explanation: There is no way to reorder the elements to obtain an arithmetic progression.
```

**Constraints:**

	`2 <= arr.length <= 1000`
	`-106 <= arr[i] <= 106`

## Approach & Key Insights

Sort the array, then verify in one pass that every adjacent difference is equal.

## Complexity Analysis

- **Time Complexity:** `O(N log N)`
- **Space Complexity:** `O(1)`

## Solution

The complete C++ solution is available in [`1502-can-make-arithmetic-progression-from-sequence.cpp`](./1502-can-make-arithmetic-progression-from-sequence.cpp).

```cpp
class Solution {
public:
    bool canMakeArithmeticProgression(vector<int>& arr) {
        sort(arr.begin(), arr.end());

        int difference = arr[1] - arr[0];

        for (int i = 2; i < arr.size(); i++) {
            if (arr[i] - arr[i - 1] != difference) {
                return false;
            }
        }

        return true;
    }
};
```
