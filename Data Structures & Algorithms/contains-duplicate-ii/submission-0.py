class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:

        n = len(nums)
        hash_map = {}

        for i in range(0,n):

            if nums[i] in hash_map:
                if abs(hash_map[nums[i]] - i) <= k:
                    return True

            hash_map[nums[i]] = i
        
        return False
        