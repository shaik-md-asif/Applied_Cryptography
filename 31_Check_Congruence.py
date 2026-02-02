# 31. Program to check the congruence of two integers modulo n

def are_congruent(a, b, n):
    return (a % n) == (b % n)

def congruence_classes(numbers, n):
    classes = {}
    for num in numbers:
        remainder = num % n
        if remainder not in classes:
            classes[remainder] = []
        classes[remainder].append(num)
    return classes

a = int(input("Enter a: "))
b = int(input("Enter b: "))
n = int(input("Enter n: "))
congruent = are_congruent(a, b, n)
print(f"{a} ≡ {b} (mod {n}): {congruent}")


# OUTPUT:
# Enter a: 7
# Enter b: 12
# Enter n: 5
# 7 ≡ 12 (mod 5): True
