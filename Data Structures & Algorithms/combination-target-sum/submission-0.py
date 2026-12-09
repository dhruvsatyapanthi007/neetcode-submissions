class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []        
        nums = sorted(nums)
        queue = collections.deque([[]])

        while queue:
            currComb = queue.popleft()

            currSum = sum(currComb)
            if currSum == target:
                res.append(currComb)
                continue

            for i in range(0, len(nums)):
                if currSum + nums[i] <= target and (len(currComb) == 0 or currComb[-1] <= nums[i]):
                    queue.append(currComb + [nums[i]])

        return res
