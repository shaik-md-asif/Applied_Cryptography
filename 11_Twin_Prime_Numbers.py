# 11. Program to identify twin prime numbers within a given range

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

def find_twin_primes(start, end):
    twin_primes = []
    for n in range(start, end - 1):
        if is_prime(n) and is_prime(n + 2):
            twin_primes.append((n, n + 2))
    return twin_primes

start = int(input("Enter start: "))
end = int(input("Enter end: "))
twins = find_twin_primes(start, end)
print(twins)


# OUTPUT:
# Enter start: 1
# Enter end: 20
# [(3, 5), (5, 7), (11, 13), (17, 19)]
