class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        max_p = 0

        for r in range(len(prices)):
            if prices[r] < prices[l]:
                l = r
            max_p = max(max_p, prices[r] - prices[l])
            
        return max_p
            