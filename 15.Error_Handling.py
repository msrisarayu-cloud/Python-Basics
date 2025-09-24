i = 5
if i%2==0:
    print("odd")
else:
    print("even")
try:
   a = int(input("Enter the numerator:"))
   b = int(input("Enter the denominator:"))
   c = a/b
   print(c)
except ZeroDivisionError:
    print("Error:Division by Zero is not possible")
try:
   a = int(input("Enter the numerator:"))
   b = int(input("Enter the denominator:"))
   c = a//b
   print(c)
except ZeroDivisionError:
    print("Error:Division by Zero is not possible")
try:
   a = int(input("Enter the numerator:"))
   b = int(input("Enter the denominator:"))
   c = a%b
   print(c)
except ZeroDivisionError:
    print("Error:Division by Zero is not possible")
try:
    i = 3
    n = int(input("Enter the n value:"))
    if i%n==0:
        print("Yes,Number is multiple of",n)
    else:
        print("No,Number is not multiple of",n)
except ZeroDivisionError:
    print("Error:Division by Zero is not possible")
try:
    rollno = int(input("Enter your rollno:"))
except ValueError:
    print("Error:given values is not in the integer data type")
try:
    list = [10,20,30]
    print(list[1])
except IndexError:
    print("Error:the given index is not in the list")
try:
    Dict = {"name":"sarayu","RollNo":"J7"}
    print(Dict["age"])
except KeyError:
    print("Error:the given key is not in the list")
try:
    sum = "5"+5
    print(sum)
except TypeError:
    print("Invalid type operation")
try:
    print(Mult)
except NameError:
    print("variable is not declared")