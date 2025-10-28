num1 = int(input("enter a number(numerator):"))
num2 = int(input("enter a number(denominator):"))

if num1%num2==0:
    print(str(num1) + " is  divisible by " + str(num2))
else:
    print(str(num1) + " is not divisible by " + str(num2))
