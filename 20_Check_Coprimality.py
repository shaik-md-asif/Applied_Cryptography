# 20. Program to check co-primality using GCD

import math

def are_coprime(a, b):
    return math.gcd(a, b) == 1

def are_pairwise_coprime(numbers):
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if math.gcd(numbers[i], numbers[j]) != 1:
                return False
    return True

nums = list(map(int, input("Enter numbers (space-separated): ").split()))
if len(nums) == 2:
    result = are_coprime(nums[0], nums[1])
    print(f"Coprime: {result}")
else:
    result = are_pairwise_coprime(nums)
    print(f"Pairwise coprime: {result}")


# OUTPUT:
# Enter numbers (space-separated): 3 5 7
# Pairwise coprime: True
