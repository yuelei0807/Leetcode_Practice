# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution(object):
    # Most naive method
    # The fundamental challenge with a singly linked list is that we can only traverse it in one direction: forward
    # To check if a sequence is a palindrome, we need to compare the beginning of the sequence with the end, moving inward.
    # since we cannot easily step backward from the tail of a singly linked list, the most intuitive method is to extract the data into a structure that does allow easy access from both ends.
    # Step-by-step process
    # 1. Extract the data: Iterate through the entire linked list from head to tail, as we visit each node, copy its value into a standard array or a list in Python.
    # 2. Check the array: Once all values are in the array, we can use the stadard two-pointer method, place one pointer at the beginning of the array and another at the end.
    # 3. Compare and converge: Compare the values at both pointers, if they match, move the pointers toward the inner part. If they ever mismatch, the sequence is not a palindrome. If the pointers meet in the middle without any mismatches, it is a palindrome.

    # Complexity Analysis
    # Time complexity: O(n)
    # We traverse the linked list of length n exactly once to copy the values, which takes O(n) time. Then, we iterate through half of the array to compare the values, which takes O(n/2) time, dropping the constants, the total time complexity remains O(n).

    # Space complexity: O(n)
    # We allocate a completely new array in memory to store the exact same n values that exist in the linked list. Therefore, the memory footprint scales linearly with the size of the input.
    def isPalindrome(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: bool
        """
        # Initialize an empty array (Python list) to store the linked list values
        values = []
        
        # Create a pointer starting at the head to traverse the linked list
        current = head
        
        # Traverse the list until the current pointer reaches the end (None)
        while current is not None:
            # Copy the integer value of the current node into our array
            values.append(current.val)
            
            # Move the pointer forward to the next node in the linked list
            current = current.next
            
        # Initialize a left pointer at the very first index of the array
        left = 0
        
        # Initialize a right pointer at the very last index of the array
        right = len(values) - 1
        
        # Loop to compare values from the outside in, until the pointers meet or cross
        while left < right:
            # If the outer values do not match, the sequence is not a palindrome
            if values[left] != values[right]:
                # Immediately return False
                return False
            
            # Move the left pointer one step towards the center
            left += 1
            
            # Move the right pointer one step towards the center
            right -= 1
            
        # If the loop finishes without finding any mismatches, it is a palindrome
        return True
    
    # The recursive method (hidden array)
    # We could try to improve upon the array method to save memory, a natrual thought is: what if we use recursion to traverse backward?
    # since recursion uses a call stack, going deep into a recursive function and then
    # returning back is functionally equivalent to traversing a list in reverse.
    # Step-by-step process:
    # The forward pointer: 
    # establish a pointer at the very beginning of the list (front_pointer), this pointer will move forward one step at a time.

    # The backward traversal via recursion: 
    # write a recursive function that calls itself on the next node until it hits the end of the linked list (the None node).

    # The unwinding comparison:
    # once the recursion hits the end, the functions start rewinding. As each recursive call returns, it passes the curent node back up the chain. At this exact monent, we compare the current node (moving backward) with the front_pointer (moving forward).
    
    # Advance the forward pointer:
    # If they match, we move the front-pointer up by one, return True, and let the next recursive call unwind. If they ever mismatch, return False immediately.

    # Complexity analysis
    # Time complexity: O(n)
    # The recursive function is called exactly once for each of the n nodes in the linked list. The logic inside the function of comparing two values and moving a pointer happens in constant O(1) time, making the overall time complexity O(n).
    # Space complexity: O(n)
    # While it feels like we are not creating a new data structure, we actually are! 
    # Everytime a function is called recursively, the computer allocates a stack frame in memory to remember where it was.
    # Since we make n recursive calls before returning, we stack n frames in memory. 
    # Therefore, the space complexity is O(n), it is actually slightly less efficient than the first approach because stack frames take up more memory overhead than a simple array.

    def isPalindromeRecursive(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: bool
        """
        # We attach the front pointer to the class instance so it can be 
        # accessed and modified inside our nested recursive function.
        self.front_pointer = head
        
        # Define the recursive helper function
        def recursively_check(current_node=head):
            # Base case: if we reach past the end of the list, it's valid so far.
            if current_node is not None:
                
                # 1. Recursively dive all the way to the end of the list first.
                # If any of the deeper recursive calls return False, return False
                if not recursively_check(current_node.next):
                    return False
                
                # 2. As recursion unwinds, compare the backward-moving current_node 
                # with the forward-moving front_pointer.
                if self.front_pointer.val != current_node.val:
                    # If they don't match, this is not a palindrome.
                    return False
                
                # 3. If they matched, advance the front pointer by one step 
                # for the next comparison in the unwinding chain.
                self.front_pointer = self.front_pointer.next
                
            # If we made it this far without returning False, it is a palindrome.
            return True

        # Kick off the recursion starting from the head of the list
        return recursively_check()
    

    # Reverse the second half in place (the optimal method)
    # To achieve O(1) space complexity, we must stop creating new arrays or replying on recursive call stack.
    # We could work entirely within the existing memory of the linked list。
    # Since the fundamental problem is that we cannot traverse backward, the optimal solution is to physically alter the second half of the linked list 
    # so that its pointers face backward
    # Step-by-step process
    # Find the middle: 
    # use two runners (known as fast and slow pointers). Imagine two pointers moving down the list
    # The fast pointer takes two steps at a time, while the slow pointer takes one step at a time.
    # By the time the fast pointer reaches the very end of the list, the slow pointer will be sitting exactly in the middle.
    # Reverse the second half:
    # Starting from the node just after the slow pointer, reverse the direction of the pointers. 
    # This is done in place, meaning we just rearrange the existing links
    # Compare both halves:
    # Now we have two 'heads' to read from, the original head of the list, and the head of the newly reversed second half.
    # Step through both halfs simultaneously, if they match all the way to the end of the second half, it's a palindrome.
    # Restore the list:
    # In the real world, it's bad practice to permanently break an input data structure unless asked to.
    # So, before returning the result, we reverse the second half back to its original state.
    
    # Complexity analysis
    # Time complexity: O(n)
    # Finding the middle takes O(n/2) time, reverse the second half takes O(n/2) time.
    # Comparing the two halves takes O(n/2). Restoring the list takes O(n/2) time.
    # Adding these up gives O(2n) time, and since we drop constants in Big O notation
    # The overal time complexity is O(n)

    # Space complexity: O(1)
    # This is the key victory. We manipulate existing pointers like fast, slow, previous, and current.
    # No matter if the linked list has 10 nodes or 10 million nodes
    # The amount of extra memory we use remains exactly the same

    def isPalindromeReverseTheSecondHalf(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: bool
        """
        # An empty list or a list with one node is automatically a palindrome
        if head is None or head.next is None:
            return True

        # Helper function to find the end of the first half using fast/slow pointers
        def end_of_first_half(node):
            fast = node
            slow = node
            # Fast moves 2 steps at a time, slow moves 1 step at a time. 
            # We check fast.next and fast.next.next to avoid NoneType errors.
            while fast.next is not None and fast.next.next is not None:
                fast = fast.next.next
                slow = slow.next
            # Slow is now at the end of the first half
            return slow

        # Helper function to reverse a linked list in-place
        def reverse_list(node):
            previous = None
            current = node
            while current is not None:
                # Temporarily store the next node
                next_node = current.next
                # Reverse the arrow to point backward
                current.next = previous
                # Move the 'previous' pointer forward to the current node
                previous = current
                # Move the 'current' pointer forward to the next node
                current = next_node
            # 'previous' will end up at the new head of the reversed list
            return previous

        # Step 1: Find the end of the first half
        first_half_end = end_of_first_half(head)
        
        # Step 2: Reverse the second half of the list
        # We pass the node right after the middle to start reversing
        second_half_start = reverse_list(first_half_end.next)

        # Step 3: Check whether or not there's a palindrome
        result = True
        first_position = head
        second_position = second_half_start
        
        # Step through both halves simultaneously
        while result and second_position is not None:
            # If the values mismatch, flag it as False
            if first_position.val != second_position.val:
                result = False
            # Advance both pointers
            first_position = first_position.next
            second_position = second_position.next

        # Step 4: Restore the list back to its original state (good practice)
        first_half_end.next = reverse_list(second_half_start)
        
        # Step 5: Return the saved boolean result
        return result

# helper function to convert a Python list into a linked list
def build_linked_list(elements):
    if not elements:
        return None
    
    head = ListNode(elements[0])
    current = head
    for value in elements[1:]:
        current.next = ListNode(value)
        current = current.next
    
    return head

if __name__ == "__main__":
    # Instantiate the solution object
    solution = Solution()

    # Define test cases as tuples: (input_array, expected_boolean)
    test_cases = [
        ([1, 2, 2, 1], True),
        ([1, 2], False),
        ([1, 2, 3, 2, 1], True),
        ([1, 2, 3, 4, 5], False),
        ([1], True)
    ]

    # run the tests using the optimal method
    print("Running Tests for isPalindromeReverseTheSecondHalf...")
    for i, (nums, expected) in enumerate(test_cases, 1):
        # Build the linked list for this specific test
        head = build_linked_list(nums)

        # Execute the optimal method
        result = solution.isPalindromeReverseTheSecondHalf(head)

        # Determine if the test passed
        status = "PASS" if result == expected else "Fail"
        
        # Print the formatted result
        print(f"Test {i}: Input: {str(nums):<15} | Expected: {str(expected):<5} | Got: {str(result):<5} -> {status}")