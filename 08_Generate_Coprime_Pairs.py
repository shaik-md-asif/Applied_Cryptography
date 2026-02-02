# 8. Program to generate all co-prime pairs up to a given number

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def generate_coprime_pairs(n):
    coprime_pairs = []
    for a in range(1, n + 1):
        for b in range(a + 1, n + 1):
            if gcd(a, b) == 1:
                coprime_pairs.append((a, b))
    return coprime_pairs

n = int(input("Enter n: "))
pairs = generate_coprime_pairs(n)
print(pairs)


# OUTPUT:
# Enter n: 5
# [(1, 2), (1, 3), (1, 4), (1, 5), (2, 3), (2, 5), (3, 4), (3, 5), (4, 5)]
