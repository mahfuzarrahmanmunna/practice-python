while True:
    a = input("Enter the str : ")
    b = a[-1::-1]
    if a == b:
        print("This str is a palindrome.")
    else:
        print("This is not palendrome.")