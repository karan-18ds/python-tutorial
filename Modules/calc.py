import calculator as cal

a = int(input("Enter First number: "))
b = int(input("Enter Second number: "))

print("Addition of", a, "and", b, "is:", cal.add(a, b))
print("Subtraction of", a, "and", b, "is:", cal.sub(a, b))
print("Multiplication of", a, "and", b, "is:", cal.mul(a, b))
print("Division of", a, "and", b, "is:", cal.div(a, b))
