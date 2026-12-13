class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:

        min_cnt = float('inf')
        left = 0 
        right = 0
        curr_sum = nums[0]
        n = len(nums)

        while right < n and left < n:

            if curr_sum >= target:
                cnt = right - left +1 
                min_cnt = min(min_cnt, cnt)
                curr_sum -= nums[left]
                left+=1
                
            
            else:
                right+=1
                if right < n:
                    curr_sum += nums[right]
        
        if min_cnt ==  float('inf'):
            return 0

        return min_cnt 


        