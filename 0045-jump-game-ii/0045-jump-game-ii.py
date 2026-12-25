class Solution:
    def jump(self, nums: list[int]) -> int:
        result = 0
        left, right = 0,0

        while right < len(nums)-1:
            jump = 0
            for idx in range(left,right+1):
                jump = max(jump,idx + nums[idx])
            left = right+1
            right =jump
            result+=1
        return result