# 5. Program to find the smallest prime factor of a given number

def smallest_prime_factor(n):
    if n < 2:
        return None
    
    if n % 2 == 0:
        return 2
    
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return i
    
    return n

n = int(input("Enter a number: "))
spf = smallest_prime_factor(n)
print(spf)


# OUTPUT:
# Enter a number: 15
# 3
