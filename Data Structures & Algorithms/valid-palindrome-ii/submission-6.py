class Solution:

    def check(self, s, left, right):

        while left < right:

            if s[left]!= s[right]:
                return False
            
            left+=1
            right-=1

        return True

    def validPalindrome(self, s: str) -> bool:

        left, right = 0, len(s)-1
        cnt = 0

        while left < right:

            if s[left] == s[right]:
                left+=1
                right-=1
            
            else:

                if cnt > 0 :
                    return False
                
                else:
                    cnt+=1
                    return self.check(s, left+1, right) or self.check(s, left, right-1)

        return True
        