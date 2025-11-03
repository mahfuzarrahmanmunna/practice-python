if __name__ == '__main__':
    N = int(input("he : "))
    list1 = []
    for _ in range(N):
        instruct, *arguments = input().split()
        if instruct == 'print': 
            print(list1)
            continue
        
        method = getattr(list1, instruct)
        if arguments:
            method(*map(int, arguments))
        else:
            method()