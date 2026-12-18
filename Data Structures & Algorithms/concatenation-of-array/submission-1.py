class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        two_n = 2 * n
        ans = [0]*two_n
        for i in range(n):
            ans[i] = nums[i]
            ans[i + n] = nums[i]

        return ans