class Solution:
    def longestValidParentheses(self, s: str) -> int:
        left, right = 0,0
        length=0
        for idx in range(len(s)):
            if s[idx] == "(":
                left+=1
            else:
                right+=1

            if left == right:
                length = max(length,left+right)
            elif left <right:
                left,right = 0,0
        
        right, left = 0,0
        for idx in range(len(s)-1,-1,-1):
            if s[idx] == "(":
                left+=1
            else:
                right+=1

            if left == right:
                length = max(length,left+right)
            elif left > right:
                left,right = 0,0
           
        return length