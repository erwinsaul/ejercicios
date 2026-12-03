def main():
    n = int(input())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    a.sort()
    b.sort()
    if a==b:
        print('SI')
    else:
        print('NO')

if __name__ == '__main__':
    main()