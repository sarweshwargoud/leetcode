class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:

        # r=0
        # l=0
        # for r in range(len(nums)):
        #     if nums[r]!=1:
        #         l=r+1
                
        #     else:
        #         r+=1
        # return r-l

        count=0
        max_count=0
        for num in nums:
            if num==1:
                count+=1
                max_count=max(max_count,count)
            else:
                count=0
        return max_count

        
        