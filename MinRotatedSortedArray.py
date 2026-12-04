# Approach:
# I used binary search to find the smallest number in the rotated array.
# I compare the middle element with the last element to decide which side to search.
# I keep narrowing the range until the minimum element is left.

class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid

        return nums[left]


# Time Complexity: O(log n)
# Space Complexity: O(1)