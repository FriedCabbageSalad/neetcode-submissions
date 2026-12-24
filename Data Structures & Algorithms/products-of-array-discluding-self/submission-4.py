class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod, zeros = 1, 0
        ans = []
        for num in nums:
            if num == 0:
                zeros = zeros + 1
            else:
                prod = prod * num

        if zeros > 1:
            return [0] * len(nums)

        for num in nums:
            if zeros == 1:
                if num == 0:
                    ans.append(prod)
                else:
                    ans.append(0)
            else:
                ans.append(int(prod / num))
            
        return ans