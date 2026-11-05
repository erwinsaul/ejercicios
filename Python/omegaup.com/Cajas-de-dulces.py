# Error de Ejecucion
def main():
    n, k = map(int, input().split())
    lista = list( map(int, input().split()) )
    r = sum(lista[:k])
    for i in range(k, n):
        r = max(r, r - lista[i-k-1] + lista[i])
    print(r)

if __name__ == "__main__":
    main()