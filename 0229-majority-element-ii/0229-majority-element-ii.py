class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        count = defaultdict(int)

        for num in nums:
            count[num] += 1

            if len(count) <= 2:
                continue
            
            new_count = defaultdict(int)
            for num, c in count.items():
                if c > 1:
                    new_count[num] = c - 1
            
            count = new_count
        
        res = []

        for n in count:
            if nums.count(n) > len(nums) // 3:
                res.append(n)
        
        return res

    # Majority Element II – Dictionary Cancellation:
# Find elements appearing more than n/3 times.
# At most TWO elements can satisfy this condition.
#
# Use a dictionary to maintain candidate frequencies.
# Traverse the array and increment the current number's count.
# If the dictionary has at most 2 candidates, continue.
# If there are 3 or more candidates:
#   Decrement every candidate's count by 1.
#   Remove candidates whose count becomes 0.
#
# This cancels one occurrence of three different elements.
# Repeat this process to eliminate impossible candidates.
#
# Finally, verify remaining candidates using nums.count().
# Only return candidates appearing more than n//3 times.
#
# Time: O(n) | Space: O(1) auxiliary (at most 2 candidates).