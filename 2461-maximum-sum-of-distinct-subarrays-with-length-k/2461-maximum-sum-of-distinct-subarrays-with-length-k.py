class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:

        max_sum=0
        i=0
        curr=0

        sett=set()

        for j in range(len(nums)):

            
            while nums[j] in sett:
                sett.remove(nums[i])
                curr-=nums[i]
    
                i+=1

            sett.add(nums[j])
            curr+=nums[j]

            if j-i+1 >k:
                sett.remove(nums[i])
                curr-=nums[i]
                i+=1
            if j-i+1 == k:
                max_sum=max(max_sum,curr)

        return max_sum





        