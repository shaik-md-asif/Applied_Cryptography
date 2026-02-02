# 44. Program to implement group operations modulo n

def group_operation(a, b, n, op='add'):
    if op == 'add':
        return (a + b) % n
    elif op == 'mul':
        return (a * b) % n
    return None

def generate_group_powers(a, n):
    powers = [1]
    current = a % n
    while current != 1 and current not in powers:
        powers.append(current)
        current = (current * a) % n
    return powers

a = int(input("Enter a: "))
b = int(input("Enter b: "))
n = int(input("Enter n: "))

add_result = group_operation(a, b, n, 'add')
mul_result = group_operation(a, b, n, 'mul')

print(f"({a} + {b}) mod {n} = {add_result}")
print(f"({a} * {b}) mod {n} = {mul_result}")


# OUTPUT:
# Enter a: 3
# Enter b: 5
# Enter n: 7
# (3 + 5) mod 7 = 1
# (3 * 5) mod 7 = 1
