list1 = [1, 2, 3, 4, 3, 2, 1]
list2 = [1, 2, 3, 4, 5, 6]

list_copy = list1.copy()
list_copy.reverse()

if (list1 == list_copy):
    print("Palindrome")
else: 
    print("Not Palindrome")

list2_copy = list2.copy()
list2_copy.reverse()
if (list2_copy == list2):
    print("Palindrome........!")
else:
    print("Not Palindrome........!")