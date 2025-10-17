def f(jamon: 42, huevos: int = 'carne'):
    print("Anotaciones:", f.__annotations__)
    print("Argumentos:", jamon, huevos)

f('maravillosa')