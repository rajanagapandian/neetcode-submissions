class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []
        n = len(nums)
        nums.sort()

        def backtrack(index, comb, res):
            if res == target:
                ans.append(comb[:])
                return

            for i in range(index, n):
                if res + nums[i] > target:
                    return
                comb.append(nums[i])
                backtrack(i, comb, res + nums[i])
                comb.pop()

        backtrack(0, [], 0)

        return ans