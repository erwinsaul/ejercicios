def main():
    n, m = map(int, input().split())
    lista = {}
    for i in range(1, m+1):
        lista[i] = 0
    
    numeros = list( map(int, input().split()) )
    for i in numeros:
        lista[i] += 1
    
    for key, value in lista.items():
        print(f'{key}: {value}')


if __name__ == '__main__':
    main()