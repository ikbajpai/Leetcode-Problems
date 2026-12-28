class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v:
                diff[max(0, i - v)] += 1
                diff[min(n - 1, i + v) + 1] -= 1
        ans = 0
        cover = 0
        extra_until = -1
        for i in range(n):
            cover += diff[i]
            if cover == 0 and i > extra_until:
                ans += 1
                extra_until = i + 2 if i + 1 < n else i
        return ans
