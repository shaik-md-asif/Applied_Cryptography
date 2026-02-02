# 21. Program to compute LCM using GCD

import math
from functools import reduce

def lcm(a, b):
    return (a * b) // math.gcd(a, b)

def lcm_multiple(numbers):
    return reduce(lcm, numbers)

nums = list(map(int, input("Enter numbers (space-separated): ").split()))
if len(nums) == 2:
    result = lcm(nums[0], nums[1])
    print(f"LCM = {result}")
else:
    result = lcm_multiple(nums)
    print(f"LCM = {result}")


# OUTPUT:
# Enter numbers (space-separated): 12
# LCM = 12
