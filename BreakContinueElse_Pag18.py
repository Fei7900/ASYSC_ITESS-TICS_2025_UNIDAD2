#break
for n in range(2, 10):
    for x in range(2, n):
        if n % x == 0:
            print(n, 'es igual a', x, '*', n/x)
            break
        else:
            print(n, 'es un numero primo')

#continue
for num in range(2, 10):
    if num % 2 == 0:
        print("Encontre un número par", num)
        continue
    print("Encontre un número", num)

#pass
while True:
    pass