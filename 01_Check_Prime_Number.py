# 1. Program to check whether a given number is a prime number or not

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

n = int(input("Enter a number: "))
result = is_prime(n)
print(f"{n} is {'prime' if result else 'not prime'}")


# OUTPUT:
# Enter a number: 17
# 17 is prime