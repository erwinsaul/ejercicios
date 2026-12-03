# MLE
def main():
    lados = list(map(int, input().split()))
    lados.sort()
    a = lados[0]
    b = lados[1]
    c = lados[2]    
    if a*a+b*b==c*c:
        print(f'{c} {b} {a}')
    else:
        print('imposible')

if __name__ == '__main__':
    main()