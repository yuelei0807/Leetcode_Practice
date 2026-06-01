from typing import List

class Solution1(object):
    def permute(self, nums):
        # Create an empty list that will collect all completed permutations
        result = []


        # Define a nested function backtrack 
        def backtrack(begin):
            # 'begin' is the index of the position we are currently trying to fill
            # The base case is: when 'begin' reached the end of the list
            # which means we have filled every position in the permutaion list
            # and we have one complete permutation
            if begin == len(nums):
                # we create a shallow copy of the entire list of 'nums'
                # and store this complete permutation in result
                result.append(nums[:])
                return
            
            # loop from the index 'begin' to the end of the list
            for i in range(begin, len(nums)):
                # we swap the element at the index 'begin' with element at index i in place
                nums[begin], nums[i] = nums[i], nums[begin]
                # With the current elements filled, we move to fill the next position 'begin + 1' with the same operations recursively 
                backtrack(begin + 1)
                # swap back nums[begin] with nums[i] to restore the original order
                # so the next iteration of the loop will choose the right elements to swap
                nums[begin], nums[i] = nums[i], nums[begin]

        # We start from deciding what to fill in the very first position
        backtrack(0)

        return result
    

class Solution2(object):
    def permute(self, nums):
        # 'result' will store all complete permutations
        result = []
        # 'used' is a boolean list, to record if each element in the original list 'nums' has been used
        # used[i] = False means nums[i] has not been placed in the 'current' list yet
        # used[i] = True means nums[i] has already been placed in the 'current' list
        used = [False] * len(nums)
        # 'current' is the permutation list we are currently building
        current = []
        def backtrack():
            # The base case: if we have placed all elements in nums into our permutation list 'current'
            # We have one completed permutation
            if len(current) == len(nums):
                # We create a shallow copy of 'current', and append it to our result
                result.append(current[:])
                return
            
            # we loop through each element in 'nums'
            for i in range(len(nums)):
                # if nums[i] has been used
                if used[i]:
                    # we need to choose another unused element, so jump to the next iteration of the for loop
                    continue

                # is the nums[i] has not been placed in the 'current'
                # we decide to use it, and mark this element as used
                used[i] = True
                # we add this element to the end of our current permutation-in-progress list
                current.append(nums[i])
                # Recurse to choose the next element to add to the current permutation-in-progress
                backtrack()
                # Un-mark nums[i] as unused, so other branches of recursion can use this element
                used[i] = False
                # Remove the last element from 'current' to restore to the state 'current' was in before this iteration
                current.pop()

        # start the backtracking recursion progress
        backtrack()
        return result
    

class Solution3(object):
    def permute(self, nums):
        # 'result' will collect all completed permutations
        result = []

        # create a nested recursive function
        def dfs(remaining, path):
            # The base case: if remaining is empty, which means nothing left to put into our permutation list
            if not remaining:
                # one complete permutation list has been formed, add it to our result
                result.append(path)
                return
            
            # loop through each element in the remaining set
            for i in range(len(remaining)):
                # choose one element in every possible position in the remaining list, and put it into our current path
                # then recursively repeat the recursion progess for the new remaining list and the new path list.
                dfs(remaining[:i] + remaining[i+1:], path + [remaining[i]])

        # start the recursion progress with the original list of nums as the remaining set, and an empty list as the beginning path set.
        dfs(nums, [])

        return result
    

class Solution4(object):
    def permute(self, nums):
        result = [[]]

        # Loop through each number in nums
        # For each 'num', we will expand every existing permutation in result
        # and insert 'num' at every possible position for each existing permutation list
        for num in nums:
            # create a temporary holding list for all newly generated permutations
            new_result = []

            # For each existing permutation list in result
            for permutation in result:
                # loop through each possible position to insert 'num'
                for i in range(len(permutation) + 1):
                    # join all 3 parts to form the newly generated permutation list
                    new_permutation = permutation[:i] + [num] + permutation[i:]
                    # append the newly generated permutation list into the temporary holding list 'new_result'
                    new_result.append(new_permutation)

            result = new_result
        # after we got all newly generated permutation lists, replace 'result' with the current list that contains all new permutation lists
        return result
    

solution1 = Solution1()
solution2 = Solution2()
solution3 = Solution3()
solution4 = Solution4()

print(solution1.permute([1, 2, 3]))
print(solution2.permute([1, 2, 3]))
print(solution3.permute([1, 2, 3]))
print(solution4.permute([1, 2, 3]))