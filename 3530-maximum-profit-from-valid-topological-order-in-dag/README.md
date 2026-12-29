# 3530. Maximum Profit from Valid Topological Order in DAG

- **Difficulty:** Hard
- **LeetCode:** https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/
- **Daily Challenge date:** 2026-12-29
- **Submission:** https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/submissions/2227160857/?envType=daily-question&envId=2026-12-29
- **Result:** Accepted — 804 / 804 testcases passed
- **Runtime:** 10720 ms
- **Memory:** 168.27 MB

## Approach

Bitmask DP over subsets: `dp[mask]` is the best profit for placing exactly the nodes in `mask` first. Each mask is extended by choosing a valid last node (in the mask, with no successor also in the mask), adding `score[v] * popcount(mask)`. Masks are processed layer by layer by popcount and vectorised with NumPy.

## Complexity

- Time: O(n * 2^n)
- Space: O(2^n)
