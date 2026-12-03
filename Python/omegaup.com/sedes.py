def main():
    n = int(input())
    menor = 10000
    mayor = 0
    for i in range(n):
        d = int(input())
        menor = min(menor, d)
        mayor = max(mayor, d)
    
    print(mayor - menor)

if __name__ == '__main__':
    main()