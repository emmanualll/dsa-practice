class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        candidate = 0
        count = 0

        for num in nums:
            if count == 0:
                candidate = num
            
            if candidate == num:
                count += 1
            else:
                count -= 1
        
        return candidate

# Boyer-Moore Voting Algorithm:
# Maintain a candidate and a count (votes).
# If count == 0, select the current element as the new candidate.
# If the current element matches the candidate, increment count.
# Otherwise, decrement count (different elements cancel each other's votes).
# Since the majority element appears more than all other elements combined,
# it cannot be completely cancelled and remains the final candidate.
# Time: O(n) | Space: O(1)