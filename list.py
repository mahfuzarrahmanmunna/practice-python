if __name__ == "__main__":
    n = int(input("n = "))
    arr = map(int, input(" ").split())

scores = list(arr)
scores_set = set(scores)

scores = list(scores_set)
scores.sort(reverse=True)


if (scores[0] > scores[1]):
    print(scores[1])
else:
    print(scores[2])