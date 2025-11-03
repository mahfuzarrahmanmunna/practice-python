num1 = int(input("Enter The first Number : "))
num2 = int(input("Enter The second Number : "))
num3 = int(input("Enter The third Number : "))

if (num1 > num2) and (num1 > num3):
    print("Number1 is gretest Number. And this number is ", num1)
elif (num2 > num1) and (num2 > num3):
    print("Number2 is largest Number. And this number is ", num2)
else:
    print("Number3 is largest numbe. And this number is ", num3)