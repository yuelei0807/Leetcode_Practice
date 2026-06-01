"""
Understanding the Problem (Verbal Walkthrough)

First, to make sure I understand the problem correctly:
I'm given an array of stock prices where the index represents the day, and the value represents the price on that day.
My goal is to find the maximum possible profit I can make with exactly one buy and one sell operation.

A key constraint is that I must buy before I can sell, so I'm strictly looking for the maximum difference between two numbers where the larger number
comes after the smaller number in the array.
If no porfit can be made, for example, if the prices are strictly decreasing, I should return 0.

The Brute Force Approach:
The most straightforward way to solve this is to simulate every possible transaction.
For every single day, I could pretend that I buy the stock on that day, and then check the prices on all the subsequent days to see what my profit would be if I sold.
I would keep track of the highest profit I find.

While this is functionally correct, it requires nested loops. 
For an array of size n, the outer loop runs n times, and the inner loop runs n - 1, n - 2, ... times.

This gives us a time complexity of O(n^2), the space complexity would be O(1) since I'm only storing a few integer variables.

Given the constraints that the array length can be up to 10^5, an O(n^2) approach will likely result in a time limit exceeded error.
But it is a good starting point to ensure the core logic is sound.

The Optimized "One Pass" Approach:
To optimize the brute force approach, I need to get rid of the nested loop. If we think about the brute force approach, 
we are doing a lot of repreated work by constantly ooking ahead.
Intead, what if we just look backward at what we've already seen?

As I iterate through the array day by day, for any give nday, the best possible profit I could make if I sold on that day is exactly the current price minus the lowest price I have seen on any previous day.
So, I only need to keep track of two things as I do a single pass through the array: 
the lowest price I've encountered so far, and the maximum profit I've calculated so far.

If I see a price lower than my tracked minimum, I update the minimum.
Otherwise, I calculate the profit if I sold today, and update the maximum profit if this new profit is higher.

This brings the time complexity down to O(n) since I only iterate through the array once, 
while keeping the space complexity at O(1).
"""

class Solution(object):
    def maxProfitBruteForce(self, stock_prices_array):
        """
        Calculate maximum profit using a brute force double loop
        Time complexity: O(n^2)
        Space complexity: O(1)

        :type: stock_prices_array: List[int]
        :rtype: int
        """

        # Initialize a variable to keep track of the highest profit we find.
        # We start at 0 since if we can't make a profit, the problem asks us to return 0.
        maximum_profit_achieved_so_far = 0

        # Determine the total number of days (length of the array) to set up loops
        total_number_of_days = len(stock_prices_array)

        # Outer loop: Iterate throuwgh every day to act as the 'buy' day
        # we go up to the second-to-last day, which is with index of total_number_of_days - 2
        # since we need at least one day after it to sell
        for current_buy_day_index in range(total_number_of_days - 1):
            # Extract the actual price for the chosen buy day for easier readability
            price_on_buy_day = stock_prices_array[current_buy_day_index]

            # Inner loop: Iterate through every day strictly after the buy day
            # starting at current_buy_day_index + 1 till the last index in the array
            # to ensure we sell after the buy day
            for current_sell_day_index in range(current_buy_day_index, total_number_of_days):
                # Extract the price for the potential sell day
                price_on_sell_day = stock_prices_array[current_sell_day_index]

                # Calculate the profit if we bought and sold on these specific days
                potential_profit = price_on_sell_day - price_on_buy_day

                # If this potential profit is greater than the best profit we've recorded so far
                if potential_profit > maximum_profit_achieved_so_far:
                    # we update the record for this new maximum potential profit
                    maximum_profit_achieved_so_far = potential_profit

        return maximum_profit_achieved_so_far
    
    def maxProfitOptimizedOnePass(self, stock_prices_array):
        """
        Calculate maximum profit using a brute force double loop
        Time complexity: O(n^2)
        Space complexity: O(1)

        :type: stock_prices_array: List[int]
        :rtype: int
        """
        # Initialize the lowest price seen to infinity
        # This ensures that the very first price we check will be strictly smaller
        # and will become the initial lowest price
        lowest_price_seen_so_far = float('inf')

        # Initialize the max profit to 0
        maximum_profit_achieved_so_far = 0

        # Iterate through the array once, looking at each price one by one.
        for current_day_price in stock_prices_array:
            # Condition 1:
            # If the price today is cheaper than the lowest price we've seen before
            if current_day_price < lowest_price_seen_so_far:
                # update the record of the lowest price
                lowest_price_seen_so_far = current_day_price

            # Condition 2:
            # if we did not find a new lower price, 
            # but instead found a potential peak to sell?
            # Then calculate the potential profit if we sold at today's price
            # assuming we bought at the 'lowest_price_seen_so_far'
            elif current_day_price - lowest_price_seen_so_far > maximum_profit_achieved_so_far:
                # update the maximum profit variable
                maximum_profit_achieved_so_far = current_day_price - lowest_price_seen_so_far

        return maximum_profit_achieved_so_far

# Test cases
if __name__ == "__main__":
    solver = Solution()

    test_case_1 = [7, 1, 5, 3, 6, 4] # Expected output: 5
    test_case_2 = [7, 6, 4, 3 ,1] # Expected output: 0
    test_case_3 = [2, 4, 1] # Expected output: 2

    print("--- Testing Brute Force Approach ---")
    print("Test case 1 (Expected 5):", solver.maxProfitBruteForce(test_case_1))
    print("Test case 2 (Expected 0):", solver.maxProfitBruteForce(test_case_2))
    print("Test case 3 (Expected 2):", solver.maxProfitBruteForce(test_case_3))

    print("--- Testing Optimized One-Pass Approach ---")
    print("Test case 1 (Expected 5):", solver.maxProfitOptimizedOnePass(test_case_1))
    print("Test case 2 (Expected 0):", solver.maxProfitOptimizedOnePass(test_case_2))
    print("Test case 3 (Expected 2):", solver.maxProfitOptimizedOnePass(test_case_3))