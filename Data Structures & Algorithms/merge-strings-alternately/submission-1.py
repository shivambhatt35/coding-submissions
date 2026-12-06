class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:

        n, m = len(word1), len(word2)
        left, right = 0,0

        res = ''

        while left < n and right < m:

            res += word1[left]
            res += word2[right]

            left+=1
            right+=1
        
        while left < n:
            res+= word1[left]
            left+=1

        while right < m:
            res+= word2[right]
            right+=1
        
        return res

        