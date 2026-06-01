"""
LeetCode 50: Pow(x, n)

Implement pow(x, n), which calculates x raised to the power n.

Constraints:
    -100.0 < x < 100.0
    -2^31 <= n <= 2^31 - 1
    n is an integer
    Either x is not zero or n > 0
    -10^4 <= x^n <= 10^4
"""


class Solution(object):
    def myPow(self, x, n):
        """
        :type x: float
        :type n: int
        :rtype: float

        This is the best solution in terms of time and space complexity.
        It uses Binary Exponentiation iteratively
        Time:  O(log n)
        Space: O(1)
        """
        # Handle negative exponent: x^(-n) = (1/x)^n
        if n < 0:
            x = 1 / x
            n = -n

        result = 1.0

        while n > 0:
            # If the current lowest bit of n is 1, multiply x into result
            if n % 2 == 1:
                result = result * x

            # Square x for the next bit position
            x = x * x

            # Move to the next bit (shift right by 1)
            n = n // 2

        return result

    
    # Below are the other 3 approaches for learning / comparison purposes.

    def myPow_bruteforce_iterative(self, x, n):
        """
        :type x: float
        :type n: int
        :rtype: float

        Approach 1: Brute-force using a loop.
        Simply multiply x by itself n times.
        Time:  O(n), too slow for large n!
        Space: O(1)
        """
        # Handle negative exponent
        if n < 0:
            x = 1 / x
            n = -n

        # Multiply x into result, iteratively do the multiplication n times
        result = 1.0
        for _ in range(n):
            result = result * x

        return result

    def myPow_bruteforce_recursive(self, x, n):
        """
        :type x: float
        :type n: int
        :rtype: float

        Approach 2: Brute-force using recursion.
        Formula: x^n = x * x^(n-1)
        Time:  O(n), too slow and will hit recursion limit!
        Space: O(n), recursive call stack
        """
        if not isinstance(n, int):
            raise TypeError("n must be an integer!")
        
        if x == 0 and n < 0:
            raise ValueError("0^negative is underfined!")
        
        def bruteforceRecursive(x, n):
             # Base case: x^0 = 1
            if n == 0:
                return 1.0
            
            # Handle negative exponent
            if n < 0:
                return 1.0 / bruteforceRecursive(x, -n)
            
            # Recursive case: x^n = x * x^(n-1)
            else:
                return x * bruteforceRecursive(x, n - 1)
            
        return bruteforceRecursive(x, n)

    def myPow_binary_recursive(self, x, n):
        """
        :type x: float
        :type n: int
        :rtype: float

        Approach 3: Binary Exponentiation (Recursive).
        Key idea:
            if n is even: x^n = (x^2)^(n/2)
            if n is odd:  x^n = x * (x^2)^((n-1)/2)
        Time:  O(log n)
        Space: O(log n), recursive call stack
        """
        # Validation runs only once, not on every recursive call
        if not isinstance(n, int):
            raise TypeError("n must be an integer!")
        if x == 0 and n < 0:
            raise ValueError("0^negative is undefined!")
        
    
        def binaryExp(x, n):
            # Base case: x^0 = 1
            if n == 0:
                return 1.0

            # Handle negative exponent
            if n < 0:
                return 1.0 / binaryExp(x, -n)

            # n is odd: pull out one x, continue with (n-1)/2 and x*x
            if n % 2 == 1:
                return x * binaryExp(x * x, (n - 1) // 2)
            # n is even: continue with n/2 and x*x
            else:
                return binaryExp(x * x, n // 2)

        return binaryExp(x, n)



# Run this file directly to see all approaches in action
if __name__ == "__main__":
    solution = Solution()

    print("Running different approaches for 1 example")

    print("\nExample 1: pow(2.00000, 10), expected value: 1024.00000")

    print(" Best solution: {}".format(solution.myPow(2.00000, 10)))

    print(" Brute force iteratively: {}".format(solution.myPow_bruteforce_iterative(2.00000, 10)))

    print(" Brute force recursively: {}".format(solution.myPow_bruteforce_recursive(2.00000, 10)))

    print(" Binary exponentiation recursively: {}".format(solution.myPow_binary_recursive(2.00000, 10)))

    # Helper for float comparison
    def check(description, actual, expected, tolerance=1e-5):
        status = "PASS" if abs(actual - expected) < tolerance else "FAIL"
        print("[{}] {}: expected {}, got {}".format(
            status, description, expected, actual))
    
    # LeetCode examples
    check("2^10", solution.myPow(2.0, 10), 1024.0)
    check("2.1^3", solution.myPow(2.1, 3), 9.261)
    check("2^-2", solution.myPow(2.0, -2), 0.25)
    
    # Edge cases
    check("5^0", solution.myPow(5.0, 0), 1.0)
    check("0^5", solution.myPow(0.0, 5), 0.0)
    check("(-2)^3", solution.myPow(-2.0, 3), -8.0)
    check("(-2)^4", solution.myPow(-2.0, 4), 16.0)
    
    # Large n (tests efficiency)
    check("1^INT_MAX", solution.myPow(1.0, 2147483647), 1.0)
    check("2^INT_MIN", solution.myPow(2.0, -2147483648), 0.0)