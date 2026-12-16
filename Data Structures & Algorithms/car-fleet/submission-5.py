class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        n = len(position)
        final_arr = []

        for i in range(n):
            final_arr.append([position[i], speed[i]])
        
        final_arr = sorted(final_arr, reverse = True)

        stack = []

        for i in final_arr:

            time = (target - i[0]) / i[1]
            stack.append(time)

            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()
            

        return len(stack) 
