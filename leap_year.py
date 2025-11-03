def is_leap(year):
    leap = False
    
    # Write your logic here
    if year / 4 == 0:
        print(not leap)
    else:
        print(leap)
    
    return leap

year = int(input("year : "))