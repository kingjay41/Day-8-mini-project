num1 = float(input("Enter number one: "))
num2 = float(input("Enter number two: "))
operator = (input("enter the operator(+, -, *, /): "))
if operator == '+':
   print("result", num1 + num2)
elif operator == '-':
   print("result", num1 - num2)
elif operator == '*':
   print("result", num1 * num2)
elif operator == '/':
   print("result", num1 / num2)
else:
	print("invalide operator")
