# 9. Program to verify Goldbach's conjecture for a given even number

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

def verify_goldbachs_conjecture(n):
    if n % 2 != 0 or n <= 2:
        return None
    
    pairs = []
    for p in range(2, n // 2 + 1):
        if is_prime(p) and is_prime(n - p):
            pairs.append((p, n - p))
    return pairs

n = int(input("Enter an even number: "))
pairs = verify_goldbachs_conjecture(n)
if pairs:
    print(pairs)
else:
    print("Invalid input")


# OUTPUT:
# Enter an even number: 10
# [(3, 7), (5, 5)]
