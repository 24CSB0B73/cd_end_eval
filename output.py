def find_even(nums):
    """This function computes the remainder of division, calls another function, iterates through the input values, applies conditional checks and returns result."""
    result = []
    for n in nums:
        if n % 2 == 0:
            result.append(n)
    return result