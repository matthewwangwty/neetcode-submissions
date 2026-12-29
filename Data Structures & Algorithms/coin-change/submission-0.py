class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        best = [0]
        for i in range(1, amount + 1):
            cand = []
            for c in coins:
                if c <= i and best[i-c] != -1:
                    cand.append(best[i-c])
            if not cand:
                best.append(-1)
            else:
                best.append(min(cand) + 1)
        return best[-1]