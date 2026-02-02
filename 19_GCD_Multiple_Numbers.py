# 19. Program to compute GCD of multiple numbers

from functools import reduce
import math

def gcd_multiple(numbers):
    return reduce(math.gcd, numbers)

nums = list(map(int, input("Enter numbers (space-separated): ").split()))
result = gcd_multiple(nums)
print(f"GCD = {result}")


# OUTPUT:
# Enter numbers (space-separated): 12 18 24
# GCD = 6
