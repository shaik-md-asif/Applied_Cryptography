# 12. Program to check whether a given number is a safe prime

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

def is_safe_prime(p):
    if not is_prime(p):
        return False, None
    
    if (p - 1) % 2 != 0:
        return False, None
    
    q = (p - 1) // 2
    if is_prime(q):
        return True, q
    return False, None

p = int(input("Enter p: "))
is_safe, sg_prime = is_safe_prime(p)
print(f"Safe prime: {is_safe}")
if is_safe:
    print(f"Sophie Germain prime: {sg_prime}")


# OUTPUT:
# Enter p: 11
# Safe prime: True
# Sophie Germain prime: 5
