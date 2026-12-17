class Solution:

    def gettime(self, mid : int, piles: List[int]) -> int:

        time = 0
        
        for i in piles:
            time += math.ceil(i/mid)
        
        return time

    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        left, right = 1, max(piles)
        result = max(piles)

        while left <= right:

            mid = (left+right)//2

            time  = self.gettime(mid, piles)

            if time <= h:
                result = min(result, mid)
                right = mid-1
            
            else:
                left = mid+1
        
        return result
        