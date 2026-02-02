# 3. Program to implement Sieve of Eratosthenes for prime number generation

def sieve_of_eratosthenes(n):
    if n < 2:
        return []
    
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            for j in range(i*i, n + 1, i):
                is_prime[j] = False
    
    primes = [i for i in range(2, n + 1) if is_prime[i]]
    return primes

n = int(input("Enter the upper limit: "))
primes = sieve_of_eratosthenes(n)
print(primes)


# OUTPUT:
# Enter the upper limit: 20
# [2, 3, 5, 7, 11, 13, 17, 19]
