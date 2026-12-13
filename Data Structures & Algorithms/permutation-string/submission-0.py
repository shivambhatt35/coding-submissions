class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        hash_map1 = defaultdict(int)
        n = len(s1)
        m = len(s2)

        if n > m:
            return False

        for i in s1:
            hash_map1[i]+=1
        
        left, right = 0, n

        hash_map2 = defaultdict(int)

        for right in range(0,n):
            hash_map2[s2[right]]+=1

        if hash_map1 == hash_map2:
            return True
        
        for right in range(n,m):
            hash_map2[s2[left]]-=1

            if hash_map2[s2[left]] == 0:
                del hash_map2[s2[left]]
            
            left+=1
            hash_map2[s2[right]]+=1

            if hash_map1 == hash_map2:
                return True
        return False


            
        