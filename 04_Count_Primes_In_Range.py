# 4. Program to count prime numbers within a given range

def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

def count_primes_in_range(start, end):
    primes = []
    for num in range(start, end + 1):
        if is_prime(num):
            primes.append(num)
    return len(primes), primes

start = int(input("Enter start: "))
end = int(input("Enter end: "))
count, primes = count_primes_in_range(start, end)
print(f"Count: {count}")
print(primes)


# OUTPUT:
# Enter start: 10
# Enter end: 30
# Count: 6
# [11, 13, 17, 19, 23, 29]
