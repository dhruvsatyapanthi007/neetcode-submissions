class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []        
        nums = sorted(nums)
        queue = collections.deque([([], 0)])

        while queue:
            currComb, startIndex = queue.popleft()

            currSum = sum(currComb)
            if currSum == target:
                res.append(currComb)
                continue

            for i in range(startIndex, len(nums)):
                if currSum + nums[i] <= target:
                    queue.append((currComb + [nums[i]], i))

        return res
