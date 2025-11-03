if __name__ == '__main__':
    x = int(input("a= : "))
    y = int(input("b= "))
    z = int(input("c = "))
    n = int(input("d = "))
    
    perm = [[i, j, k] for i in range(x+1) for j in range(y+1) for k in range(z+1) if i+j+k != n]
    
    print(perm)