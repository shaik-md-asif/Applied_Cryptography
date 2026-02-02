# 14. Program to check whether a number can be expressed as a product of two primes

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

def is_product_of_two_primes(n):
    if n < 4:
        return False, None, None
    
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            quotient = n // i
            if is_prime(i) and is_prime(quotient):
                return True, i, quotient
    
    return False, None, None

n = int(input("Enter a number: "))
is_semiprime, p1, p2 = is_product_of_two_primes(n)
if is_semiprime:
    print(f"{n} = {p1} * {p2}")
else:
    print("Not a semiprime")


# OUTPUT:
# Enter a number: 15
# 15 = 3 * 5
