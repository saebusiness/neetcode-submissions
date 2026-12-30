class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles.sort()

        l = 1
        r = piles[-1]
        print(str(r))

        while l <= r:
            mid = (l + r) // 2
            time = 0
            for i in piles:
                time += math.ceil(float(i)/float(mid))
            
            if time <= h:
                good = mid
                r = mid - 1
            else:
                l = mid + 1

        return good
