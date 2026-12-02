num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

print(f"The sum is: {round(num1 + num2, 2)}")
print(f"The difference is: {round(num1 - num2, 2)}")
print(f"The product is: {round(num1 * num2, 2)}")





if num2 == 0:
    print(f"\nCannot perform division or floor division by zero.")
else:
    print(f"\nThe quotient is: {round(num1 / num2, 2)}")
    print(f"The floor division is: {round(num1 // num2, 2)}")
    print(f"The remainder is: {round(num1 % num2, 2)}")