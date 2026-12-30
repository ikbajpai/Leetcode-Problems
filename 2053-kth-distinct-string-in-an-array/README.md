# 2053. Kth Distinct String in an Array

- Difficulty: Easy
- Problem: https://leetcode.com/problems/kth-distinct-string-in-an-array/
- Daily Challenge date: 2026-12-30
- Submission: https://leetcode.com/problems/kth-distinct-string-in-an-array/submissions/2227817950/?envType=daily-question&envId=2026-12-30
- Result: Accepted (66 / 66 test cases passed)
- Runtime: 3 ms (Beats 46.98%)
- Memory: 19.22 MB (Beats 70.00%)

## Approach

Count how often each string occurs using a dictionary, then scan the array again in order and return the k-th string whose count is exactly one. If there are fewer than k such strings, return an empty string.

## Complexity

- Time: O(n)
- Space: O(n)
