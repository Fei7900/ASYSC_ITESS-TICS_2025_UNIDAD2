x = int(input("Ingresa un entero, por favor: "))
if x < 0:
    x = 0
    print('Negativo, se cambio a cero')
elif x == 0:
    print('Cero')
elif x == 1:
    print('Uno')
elif x > 1:
    print('Mas')