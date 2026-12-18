class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        two_n = 2 * n
        ans = [0]*two_n
        for i in range(n):
            ans[i] = nums[i]
            ans[i + n] = nums[i]

        return ans

'''
Explaining the lines:
3. It gets the length of the array numbers
4. two_n multiplies it by 2 because we want ans to be twice the size
5. Then this line that was causing me errors even tho the logic was correct. What was incorrect was the fact that I should have init the [] as 0 because without it
pt-ython is crashing out and saying, what should i times it with? ou get
6. Starts to get normals, goes through the list
7. adds nums[i] into ans[i] as the questionr recquired
8. Same for ans[i + n]
9. Then returns a finished ans.
'''