# 40. Program to identify zero divisors in a ring

def find_zero_divisors(elements, n):
    zero_divisors = []
    for a in elements:
        if a == 0:
            continue
        for b in elements:
            if b == 0:
                continue
            if (a * b) % n == 0:
                if a not in zero_divisors:
                    zero_divisors.append(a)
                break
    return zero_divisors

def is_integral_domain(elements, n):
    return len(find_zero_divisors(elements, n)) == 0

n = int(input("Enter n: "))
elements = list(map(int, input("Enter elements (space-separated): ").split()))

zero_divisors = find_zero_divisors(elements, n)
integral = is_integral_domain(elements, n)

print(f"Zero divisors: {zero_divisors}")
print(f"Integral domain: {integral}")


# OUTPUT:
# Enter n: 6
# Enter elements (space-separated): 0 1 2 3 4 5
# Zero divisors: [2, 3, 4]
# Integral domain: False
