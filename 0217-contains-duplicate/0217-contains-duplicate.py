class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        # n=len(nums)

        return len(set(nums)) < len(nums)# as we know sets accepts only unique elemts so ...
        #so if wee add aalll elemnts in set then only unique eleemts added and duplicates got removed then 
        # by removing duplicate then length of set got reduced ...if reduced less than original False (contain diplcates) else Treu(if length same)
        # for i in range(0,n-1):
        #     if nums[i] in nums[i+1 :]:
        #         return True
        #     elif nums[i] in nums[:i] :

        #         return True
        #     else :
        #         return False

        # sett=set()

        # for num in nums:
        #     if num in sett:
        #         return True
        #     sett.add(num)
        # return False
    
            
        