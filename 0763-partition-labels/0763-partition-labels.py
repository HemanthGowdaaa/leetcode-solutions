class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        last = {}
        res = []
        start, end = 0,0

        for i,c in enumerate(s):
            last[c]=i
        
        for i,c in enumerate(s):
            start +=1
            end = max(end,last[c])
            if i == end:
                res.append(start)
                start=0
        return res
