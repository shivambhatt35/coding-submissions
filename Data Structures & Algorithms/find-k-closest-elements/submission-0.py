import heapq

class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        
        a = []

        for i in arr:

            dist = abs(i - x)

            a.append([dist, i])

        heapq.heapify(a)

        res = []

        while k > 0:
            res.append(heapq.heappop(a)[1])
            k-=1
        
        return sorted(res)


