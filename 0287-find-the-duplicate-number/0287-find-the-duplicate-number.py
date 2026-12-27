class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        slow, fast = 0, 0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
            
        start = 0
        while start != slow:
            start = nums[start]
            slow = nums[slow]

        return start


# Find Duplicate Number – Floyd's Cycle Detection:
# Treat the array as a linked list.
# Each index is a node, and nums[index] is its next pointer.
# Example: index 0 -> nums[0] -> next index 1.
#
# Since the array contains n+1 elements with values from 1 to n,
# at least one value must be duplicated (Pigeonhole Principle).
# The duplicate creates a cycle in the index traversal.
#
# Phase 1: Detect a meeting point inside the cycle.
#   Slow moves one step: slow = nums[slow].
#   Fast moves two steps: fast = nums[nums[fast]].
#   Continue until both pointers meet.
#
# Phase 2: Find the cycle entrance.
#   Place a new pointer at index 0.
#   Move both pointers one step at a time.
#   Their meeting point is the beginning of the cycle.
#   This corresponds to the duplicate number.
#
# Return the cycle entrance.
#
# Time: O(n) | Space: O(1).
# No modification of the original array.