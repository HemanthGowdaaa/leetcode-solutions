class Solution:
    def numSquares(self, n: int) -> int:
        squares = []
        i = 1
        while i*i <= n:
            squares.append(i*i)
            i+=1
        
        dp = [n+1]*(n+1)
        dp[0]=0

        for num in range(n+1):
            for sq in squares:
                if num - sq >= 0: 
                    dp[num]= min(dp[num],dp[num-sq]+1)
    
        return dp[n]


