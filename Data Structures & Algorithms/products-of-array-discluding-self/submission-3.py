class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        n = len(nums)
        prefix_mul, suffix_mul  = [1]*n, [1]*n

        p = 1
        for i in range(0,n):
            prefix_mul[i] = p
            p*= nums[i]
        
        s = 1

        for i in range(n-1,-1,-1):

            suffix_mul[i] = s
            s*= nums[i]

        res = [0]*n
        for i in range(n):

            res[i] = prefix_mul[i] * suffix_mul[i]
        
        return res

        