#Simple Calculator
print("1.Addition")
print("2.Subtraction")
print("3.Multiplication")
print("4.Division")

choice = input("Choose an operation:")
if choice.lower() in ["addition", "subtraction","multiplication","division","1","2","3","4"]:
 num1 = float(input("Enter the first number:"))
 num2 = float(input("Enter the second number:"))

 if choice.lower() in ["addition","1"]:
  print("Result=", num1+num2)

 elif choice.lower() in ["subtraction","2"]:
  print("Result=", num1 - num2)

 elif choice.lower() in ["multiplication" , "3"]:
  print("Result=",num1*num2)

 elif choice.lower() in ["division", "4"]:
  try:
   print("Result=", num1/num2)
  except ZeroDivisionError:
   print("Cannot divide by zero")


else:
 print("Invalid input")