# Error de Ejecucion

def main():
    n = int(input())
    lista = list( map(int, input().split()) )
    lista.sort()
    print(*lista)

if __name__ == '__main__':
    main()