# 1791. Find Center of Star Graph

- Difficulty: Easy
- LeetCode problem: https://leetcode.com/problems/find-center-of-star-graph/description/?envType=daily-question&envId=2026-12-31
- Daily Challenge date: 2026-12-31
- Submission: https://leetcode.com/problems/find-center-of-star-graph/submissions/2228578617/?envType=daily-question&envId=2026-12-31
- Result: Accepted (61/61 test cases)
- Runtime: 0 ms (Beats 100.00%)
- Memory: 43.77 MB (Beats 28.37%)

## Approach

In a star graph, the centre is the node common to the first two edges. Check whether the first endpoint of the first edge appears in the second edge; if so it is the centre, otherwise the other endpoint of the first edge is.

## Complexity

- Time: O(1)
- Space: O(1) additional space
