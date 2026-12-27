# 3894. Traffic Signal Color

- **Difficulty:** Easy
- **LeetCode:** https://leetcode.com/problems/traffic-signal-color/
- **Daily Challenge:** 27 Dec 2026
- **Submission:** https://leetcode.com/problems/traffic-signal-color/submissions/2225943379/
- **Result:** Accepted (999/999 test cases), 0 ms, 19.16 MB

## Approach

Directly map the timer value to the stated colour rules: `0` is Green, `30` is Orange, and `31-90` inclusive is Red. Every other value is Invalid.

**Complexity:** O(1) time, O(1) extra space.
