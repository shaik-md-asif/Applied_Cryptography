# 33. Program to implement arithmetic operations in ℤₙ

class ModularInteger:
    def __init__(self, value, modulus):
        self.value = value % modulus
        self.modulus = modulus
    
    def __add__(self, other):
        if isinstance(other, ModularInteger):
            return ModularInteger(self.value + other.value, self.modulus)
        return ModularInteger(self.value + other, self.modulus)
    
    def __mul__(self, other):
        if isinstance(other, ModularInteger):
            return ModularInteger(self.value * other.value, self.modulus)
        return ModularInteger(self.value * other, self.modulus)
    
    def __pow__(self, exp):
        return ModularInteger(pow(self.value, exp, self.modulus), self.modulus)
    
    def __repr__(self):
        return f"{self.value}"

a = int(input("Enter a: "))
b = int(input("Enter b: "))
m = int(input("Enter m: "))

ma = ModularInteger(a, m)
mb = ModularInteger(b, m)

add_result = ma + mb
mul_result = ma * mb
pow_result = ma ** 2

print(f"{a} + {b} mod {m} = {add_result}")
print(f"{a} * {b} mod {m} = {mul_result}")
print(f"{a}^2 mod {m} = {pow_result}")


# OUTPUT:
# Enter a: 3
# Enter b: 4
# Enter m: 7
# 3 + 4 mod 7 = 0
# 3 * 4 mod 7 = 5
# 3^2 mod 7 = 2
