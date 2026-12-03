def main():
    lista = list( map(int, input().split()) )
    lista.sort(reverse=True)
    for i in lista:
        print(i, end=' ')

if __name__ == '__main__':
    main()