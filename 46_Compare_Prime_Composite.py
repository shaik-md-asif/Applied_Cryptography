# 46. Program to compare algebraic structures for prime and composite moduli

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def analyze_zn(n):
    is_p = is_prime(n)
    
    zero_divisors = []
    for a in range(1, n):
        for b in range(1, n):
            if (a * b) % n == 0:
                if a not in zero_divisors:
                    zero_divisors.append(a)
                break
    
    return is_p, zero_divisors

p = int(input("Enter prime p: "))
c = int(input("Enter composite c: "))

is_p_prime, zp_divisors = analyze_zn(p)
is_c_prime, zc_divisors = analyze_zn(c)

print(f"Z{p}: Prime - Zero divisors: {zp_divisors}")
print(f"Z{c}: Composite - Zero divisors: {zc_divisors}")


# OUTPUT:
# Enter prime p: 7
# Enter composite c: 6
# Z7: Prime - Zero divisors: []
# Z6: Composite - Zero divisors: [2, 3, 4]
