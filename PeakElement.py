# Approach:
# I used binary search to find a peak element in the array.
# I compare the middle element with the next element to check which direction is going uphill.
# If the next element is bigger, I search the right side; otherwise, I search the left side.

class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            if nums[mid] < nums[mid + 1]:
                left = mid + 1
            else:
                right = mid

        return left


# Time Complexity: O(log n)
# Space Complexity: O(1)