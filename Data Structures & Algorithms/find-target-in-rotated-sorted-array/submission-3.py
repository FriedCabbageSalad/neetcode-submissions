class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        l = 0
        r = n - 1   
        while l < r:
            mid = (l + r) //2     
            if nums[mid] > nums[r]:
                l = mid + 1
            else:
                r = mid
        pivot = l

        def binary_search(left: int, right: int) -> int:
            while left <= right:
                mid = (left + right) // 2
                if nums[mid] == target:
                    return mid
                if nums[mid] < target:
                    left = mid + 1
                if nums[mid] > target:
                    right = mid - 1
            return -1

        lhs = binary_search(0, pivot - 1)
        rhs = binary_search(pivot, n - 1)
        if lhs != -1:
            return lhs
        return rhs

            