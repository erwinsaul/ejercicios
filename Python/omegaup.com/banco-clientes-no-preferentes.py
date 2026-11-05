def main():
    n = int(input())
    pila = []
    cola = []
    for i in range(n):
        op = input().split()
        if len(op) == 3:
            e, a, nombre = op
            if a == "1":
                cola.append(nombre)
            else:
                pila.append(nombre)
        else:
            a, fila = op
            if fila == "1":
                if cola:
                    print(cola.pop(0))                
            else:
                if pila:
                    print(pila.pop())


if __name__ == "__main__":
    main()