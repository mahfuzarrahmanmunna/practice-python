if name == 'main':
    n = int(input("hi : "))
    index = 1
    result = []
    numbers = []
    names = []

for i in range(n):
    name = input()
    score = float(input())
    arr = []
    arr.append(name)
    arr.append(score)
    result.append(arr)


minVal = result[0][index]
for i in range(1, len(result)):
    if minVal > result[i][index]:
        minVal = result[i][index]


for i in range(len(result)):
    if result[i][index] != minVal:
        val = result[i][index]
        numbers.append(val)

secondMinVal = min(numbers)

for i in range(len(result)):
    if result[i][index] == secondMinVal:
        names.append(result[i][0])

names.sort()
for i in range(len(names)):
    print(names[i])