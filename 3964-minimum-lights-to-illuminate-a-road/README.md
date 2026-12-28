# 3964. Minimum Lights to Illuminate a Road

- Difficulty: Medium
- Problem: https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/
- Daily Challenge date: 2026-12-28
- Submission: https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/submissions/2226392964/
- Result: Accepted, 999/999 test cases
- Runtime: 242 ms (beats 67.86%)
- Memory: 31.33 MB (beats 49.11%)

## Approach

Build existing coverage with a difference array, then scan left to right and greedily add a light at `i + 1` whenever position `i` is still dark, covering `i` to `i + 2`.

## Complexity

- Time: O(n)
- Space: O(n)
