class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        

        n = len(nums)
        res = [0] * (n+1)

        for i in nums:

            if i > 0 and i <= n+1:
                res[i-1] = i

            else:
                continue
        
        for i in range(0,n+1):
            if res[i] == 0:
                return i+1
