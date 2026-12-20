class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ans = []
        n = len(nums)

        def backtrack(start, comb):
            ans.append(comb[:])

            for i in range(start, n):
                comb.append(nums[i])
                backtrack(i+1, comb)
                comb.pop()

        backtrack(0, [])

        return ans