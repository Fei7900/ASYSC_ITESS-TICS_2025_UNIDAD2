letras = ['a','b','c','d','e','f','g']
print(letras)
#reemplazar valores
letras[2:5] = ['C','D','E']
print(letras)
#borrarlas
letras[2:5] = []
print(letras)
#borrar lista
letras[:] = []
print(letras)

#len sirve para listas tambien
letras = ['a','b','c']
print(len(letras))

#anidar listas
a = ['a','b','c']
n = [1,2,3]
x = [a,n]

print(x)
print(x[0])
print(x[0][1])