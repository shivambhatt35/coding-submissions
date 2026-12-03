class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        s = set()

        for i in nums:
            s.add(i)
        
        if not s:
            return 0
        
        length, max_length = 1, 1

        for i in nums:

            if i-1 in s:
                continue
            
            else:

                while i+1 in s:
                    length+=1
                    max_length = max(max_length, length)
                    i+=1
                    
            length = 1
        return max_length 

        