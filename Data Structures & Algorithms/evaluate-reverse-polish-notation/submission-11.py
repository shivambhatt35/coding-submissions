class Solution:
    def evalRPN(self, tokens: List[str]) -> int:


        stack = []
        res = 0

        for i in tokens:

            if i in ('+', '-', '*', '/'):

                if len(stack) > 1 :

                    first_ele = int(stack[-1])
                    stack.pop()
                    second_ele = int(stack[-1])
                    stack.pop()

                    if i == '+':
                        res = first_ele + second_ele
                    elif i == '*':
                        res = first_ele * second_ele
                    elif i == '-':
                        res = second_ele - first_ele
                    elif i == '/':
                        res = second_ele / first_ele
                    
                    stack.append(int(res))
            
            else:
                stack.append(int(i))
        
        return stack[-1]



        