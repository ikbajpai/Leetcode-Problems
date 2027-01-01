# 0278. First Bad Version

- Difficulty: Easy
- LeetCode problem: https://leetcode.com/problems/first-bad-version/description/?envType=daily-question&envId=2027-01-01
- Daily Challenge date: 2027-01-01
- Submission: https://leetcode.com/problems/first-bad-version/submissions/2229258981/?envType=daily-question&envId=2027-01-01
- Result: Accepted (24/24 test cases)
- Runtime: 49 ms (Beats 25.36%)
- Memory: 19.22 MB (Beats 5.27%)

## Approach

Binary search over versions 1..n for the first bad version, narrowing the upper bound when the middle version is bad and raising the lower bound otherwise.

## Complexity

- Time: O(log n)
- Space: O(1) additional space
