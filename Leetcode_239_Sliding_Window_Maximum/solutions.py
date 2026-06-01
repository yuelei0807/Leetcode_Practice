from collections import deque
import heapq


class Solution(object):
    def maxSlidingWindowBestSolution(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        # Time Complexity: O(n)
        # Space Complexity: O(k)
        result = [] # Create an empty result list
        dq = deque() # Create an empty deque

        # Loop through every element in nums
        for i in range (len(nums)):
            # Remove indices that are out of window
            # If the index of the current biggest element is out of the current sliding winder
            # Then this current biggest element's index is for the last round of sliding window
            if dq and dq[0] < i - k + 1:
                dq.popleft() # So it's not valid for this sliding window, then we should remove the index of the old biggest element

            # if the element of the current checked index in the new round of sliding window is larger than the element indicated by the back of the deque
            while dq and nums[dq[-1]] < nums[i]:
                dq.pop() # then the element indicated by the back of the deque should never be the maximum in this new round of sliding window
                # so we should remove this element indicated by the back of the deque
                # If the deque is still not empty, we keep check if the current checked element nums[i] is bigger than the element indicated by the current back of the deque
                # so we could only keep the index in the deque corresponding to the current biggest element in the current sliding window
            dq.append(i)

            # We check if we can reach at least the first sliding window right bound
            if i >= k - 1:
                # we know we finish finding the maximum of the current sliding window, so we could record the current maximum
                result.append(nums[dq[0]])

        return result
    
    def bruteForceMaxSlidingWindow(self, nums, k):
        # Time Complexity: O(n * k)
        # Space Complexity: O(1)
        result = []

        # Loop through the starting index of each window
        for i in range(len(nums) - k + 1):
            window = nums[i : i + k] # Create the slice of the current window
            result.append(max(window)) # We record the maximum value in the current window

        return result
    
    def maxHeapSlidingWindow(self, nums, k):
        # Time Complexity: O(n * logn), get the max in the a heap takes time of O(1), but removing old elements takes O(logn)
        # Space Complexity: O(n) 
        result = []
        max_heap = []

        # Loop through every element and its index
        for i, num in enumerate(nums):
            # push the current (-num) with its index into the heap
            heapq.heappush(max_heap, (-num, i))

            # Check if the index of the current biggest value is within the current sliding window
            while max_heap[0][1] < i - k + 1:
                # We peek the top of the heap, and remove the top since it's out of the current sliding window range
                heapq.heappop(max_heap)
                # Keep checking if the index of the current biggest element is out of the range
                # so to only keep the new biggest element for the new sliding window

            if i >= k - 1:
                result.append(-max_heap[0][0])

        return result
    
solution = Solution()

nums, k, expected = [1, 3, -1, -3, 5, 3, 6, 7], 3, [3, 3, 5, 5, 6, 7]

print("Brute Force: ",solution.bruteForceMaxSlidingWindow(nums, k) == expected)
print("\nMax Heap: ",solution.maxHeapSlidingWindow(nums, k) == expected)
print("\nbest Solution: ", solution.maxSlidingWindowBestSolution(nums, k) == expected)
