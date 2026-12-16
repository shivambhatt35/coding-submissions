class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        n = len(temperatures)
        result = [0] * n
        

        stack  = []

        for index, value in enumerate(temperatures):

            if len(stack) == 0:
                stack.append([value, index])

            else:

                while len(stack) > 0 and value > stack[-1][0] :

                    result[stack[-1][1]] = index - stack[-1][1]
                    stack.pop()
                    
            stack.append([value, index])

        return result