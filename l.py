if __name__ == '__main__':

    num_integers = int(input())

    list_integers = list(map(input().split()))

    tuple_integers = tuple(list_integers)

    print(hash(tuple_integers))