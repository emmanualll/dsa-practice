from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        dq = deque()
        ans = []

        for i in range(len(nums)):

            #remove the older ones
            if dq and dq[0] <= i - k:
                dq.popleft()
            
            #if the number is weak, pop it i.e., if the nwer number i bigger than the older one, then older number can never be the max again
            while dq and nums[dq[-1]] <= nums[i]:
                dq.pop()
            
            dq.append(i)

            #the max will always be the first elemenet in dequq
            if i >= k - 1:
                ans.append(nums[dq[0]])

        return ans