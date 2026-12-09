class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates = sorted(candidates)

        def traverse(curr, currSum, startIndex):
            if currSum == target:
                res.append(list(curr))
            elif currSum < target:
                for i in range(startIndex + 1, len(candidates)):
                    if i == startIndex + 1 or candidates[i] != candidates[i - 1]:
                        curr.append(candidates[i])
                        traverse(curr, currSum + candidates[i], i)
                        curr.pop()

        traverse([], 0, -1)

        return res
