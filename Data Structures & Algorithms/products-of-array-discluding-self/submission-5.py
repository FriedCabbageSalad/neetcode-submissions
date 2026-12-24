class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        pre = [0] * n
        suf = [0] * n
        ans = [0] * n
        pre[0], suf[n - 1] = 1, 1
        for i in range(n - 1):
            pre[i + 1] = pre[i] * nums[i]

        for i in range(n - 1, 0, -1):
            suf[i - 1] = suf[i] * nums[i]

        for i in range(n):
            ans[i] = pre[i] * suf[i]
        
        return ans
