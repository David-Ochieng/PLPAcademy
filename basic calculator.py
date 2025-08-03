#ask user for input
num1 = float(input("enter number:"))
operator = input("enter operator(+,-,/,*):")
num2 = float(input("enter number:"))

#calculations
if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    if num2!= 0:
        result = num1/num2
    else:
        print("error:cant divide by zero")

else:
    print("Invalid operator.")


#output result
print(f"the results of {num1}{operator}{num2} is:{result}")
