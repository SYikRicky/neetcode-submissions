class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        if target < nums[0]:
            return 0

        l, r = 0, len(nums) - 1

        if target > nums[r]:
            return r + 1

        while l <= r:
            m = l + (r - l) // 2
            print(m)
            if nums[m] == target:
                return m
            elif nums[m] < target:
                l = m + 1
            elif nums[m] > target:
                r = m - 1
            
        if nums[m] < target:
            return l

        if nums[m] > target:
            return r
        
