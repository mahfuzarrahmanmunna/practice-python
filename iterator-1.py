def is_leap(year):
    leap = False
    if year % 4 == 0:
        if year % 100 == 0:
            if year % 400 == 0:
                print(not leap)
            else:
                print(leap)
        else:
            print(not leap)
    else:
        print(leap)

    # Write your logic here
    return leap


year = int(input("f: "))
print(is_leap(year))