class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        
        hash_map = defaultdict(int)
        n = len(nums)

        for i in nums:
            hash_map[i]+=1

        res = []
        for index, value in hash_map.items():

            if value > n/3:
                res.append(index)
        
        return res