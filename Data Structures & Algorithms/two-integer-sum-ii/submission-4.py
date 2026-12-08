class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        n = len(numbers)
        hash_map = defaultdict(int)

        for i in range(0,n):
            hash_map[numbers[i]] = i  
        
        for i in range(0,n):

            required_target = target - numbers[i]

            if required_target in hash_map:
                return [i+1, hash_map[required_target]+1]
            

            
