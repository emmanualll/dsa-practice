import heapq

class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        heap = []

        for num in nums:
            heapq.heappush(heap, num)

            if len(heap) > k:
                heapq.heappop(heap)
        
        return heap[0]
        

#i tried to do the quick select methos, but the tle error came up, 
#so used this heap method where we take a heap of k size and keep removing the smallest element in the heap for every element that's added if its greater than the heap size
#and we return the first element in the heap, since that will be the kth largest element (since heap store numbers, where the parent is lesser than or equal to the children)