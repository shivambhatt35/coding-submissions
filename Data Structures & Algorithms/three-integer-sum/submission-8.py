class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        hash_map = {}
        nums.sort()
        n = len(nums)
        target = 0
        s = set()

        for index, value in enumerate(nums):
            hash_map[value] = index

        for i in range(n - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            for j in range(i + 1, n - 1):
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue

                required = target - (nums[i] + nums[j])

                if required < nums[j]:
                    break

                if hash_map.get(required, -1) > j:
                    s.add((nums[i], nums[j], required))

        return [list(a) for a in s]