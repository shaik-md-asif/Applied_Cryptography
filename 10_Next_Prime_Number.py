# 10. Program to find the next prime number greater than a given number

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

def next_prime(n):
    candidate = n + 1
    while not is_prime(candidate):
        candidate += 1
    return candidate

n = int(input("Enter a number: "))
next_p = next_prime(n)
print(next_p)


# OUTPUT:
# Enter a number: 10
# 11
