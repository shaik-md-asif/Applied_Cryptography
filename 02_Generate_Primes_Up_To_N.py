# 2. Program to generate all prime numbers up to a given number

def generate_primes(n):
    def is_prime(num):
        if num < 2:
            return False
        if num == 2:
            return True
        if num % 2 == 0:
            return False
        for i in range(3, int(num**0.5) + 1, 2):
            if num % i == 0:
                return False
        return True
    
    primes = []
    for i in range(2, n + 1):
        if is_prime(i):
            primes.append(i)
    return primes

n = int(input("Enter the upper limit: "))
primes = generate_primes(n)
print(primes)


# OUTPUT:
# Enter the upper limit: 20
# [2, 3, 5, 7, 11, 13, 17, 19]
