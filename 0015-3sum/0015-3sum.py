class Solution:
    def threeSum(self, nums):

        # ans = set()
        # n = len(nums)

        # for i in range(n):

        #     seen = set()

        #     for j in range(i + 1, n):

        #         third = -(nums[i] + nums[j])

        #         if third in seen:
        #             ans.add(tuple(sorted((nums[i], nums[j], third))))

        #         seen.add(nums[j])

        # return list(ans)
        nums.sort()
        ans = set()
        n = len(nums)

        for i in range(n - 2):

            if i > 0 and nums[i] == nums[i - 1]:
                continue

            if nums[i] > 0:
                break

            seen = set()

            for j in range(i + 1, n):

                third = -(nums[i] + nums[j])

                if third in seen:
                    ans.add((nums[i], third, nums[j]))

                seen.add(nums[j])

        return [list(t) for t in ans]