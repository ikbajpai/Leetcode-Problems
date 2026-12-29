import numpy as np

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        succ = [0] * n
        for u, v in edges:
            succ[u] |= 1 << v
        succ_arr = np.array(succ, dtype=np.int32)
        score_arr = np.array(score, dtype=np.int32)
        bits = (1 << np.arange(n, dtype=np.int32)).astype(np.int32)
        size = 1 << n
        dp = np.full(size, -1, dtype=np.int32)
        dp[0] = 0
        masks = np.arange(size, dtype=np.int32)
        table = np.array([bin(i).count('1') for i in range(65536)], dtype=np.uint8)
        pop = table[masks & 0xFFFF] + table[(masks >> 16) & 0xFFFF]
        order = np.argsort(pop, kind='stable').astype(np.int32)
        counts = np.bincount(pop, minlength=n + 1)
        offsets = np.concatenate(([0], np.cumsum(counts)))
        for k in range(n):
            targets = order[offsets[k + 1]:offsets[k + 2]]
            add = score_arr * (k + 1)
            for start in range(0, len(targets), 32768):
                t = targets[start:start + 32768, None]
                src = t ^ bits
                dp_src = dp[src]
                valid = ((t & bits) != 0) & ((t & succ_arr) == 0) & (dp_src >= 0)
                cand = np.where(valid, dp_src + add, -1)
                dp[targets[start:start + 32768]] = cand.max(axis=1)
        return int(dp[size - 1])
