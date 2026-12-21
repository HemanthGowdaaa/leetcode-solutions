class Solution:
    def findLongestChain(self, pairs: list[list[int]]) -> int:
        n=len(pairs)
        if n == 1:
            return 1
        pairs.sort(key = lambda p:p[1])
        result = 1
        end = pairs[0][1]
        for i in range(1,n):
            if end < pairs[i][0]:
                end = pairs[i][1]
                result+=1
        
        return result
