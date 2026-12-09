class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = [[]]
        nums = sorted(nums)
        
        for i in range(0, len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            totalSets = len(res)
            for j in range(0, totalSets):
                res.append(res[j] + [nums[i]])

        return res
