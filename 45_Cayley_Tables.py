# 45. Program to construct Cayley tables for algebraic structures

def generate_cayley_table(elements, n, op='add'):
    size = len(elements)
    table = [[0] * size for _ in range(size)]
    
    for i, a in enumerate(elements):
        for j, b in enumerate(elements):
            if op == 'add':
                table[i][j] = (a + b) % n
            elif op == 'mul':
                table[i][j] = (a * b) % n
    
    return table

def print_cayley_table(elements, table):
    print("  ", end="")
    for elem in elements:
        print(f"{elem:3}", end="")
    print()
    
    for i, a in enumerate(elements):
        print(f"{a} ", end="")
        for j in range(len(elements)):
            print(f"{table[i][j]:3}", end="")
        print()

n = int(input("Enter n: "))
elements = list(map(int, input("Enter elements (space-separated): ").split()))

table = generate_cayley_table(elements, n, 'add')
print("Cayley Table (Addition):")
print_cayley_table(elements, table)


# OUTPUT:
# Enter n: 5
# Enter elements (space-separated): 0 1 2 3 4
# Cayley Table (Addition):
#     0  1  2  3  4
# 0   0  1  2  3  4
# 1   1  2  3  4  0
# 2   2  3  4  0  1
# 3   3  4  0  1  2
# 4   4  0  1  2  3
