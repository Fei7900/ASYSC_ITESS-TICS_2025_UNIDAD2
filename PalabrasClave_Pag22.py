#Palabras clave como argumentos
def loro(tension, estado='muerto', accion='explotar', tipo='Azul Nordico'):
 print("-- Este loro no va a", accion, end=' ')
 print("si le aplicás", tension, "voltios.")
 print("-- Gran plumaje tiene el", tipo)
 print("-- Está", estado, "!")

loro(1000)
loro(tension=1000)
loro(tension=1000000, accion='VOOOOOM')
loro(accion='VOOOOOM', tension=1000000)
loro('un millón', 'despojado de vida', 'saltar')

#Argumentos arbitrarios
def ventadequeso(tipo, *argumentos, **palabrasclaves):
 print("-- ¿Tiene", tipo, "?")
 print("-- Lo siento, nos quedamos sin", tipo)
 for arg in argumentos:
    print(arg)
    print("-" * 40)
    claves = sorted(palabrasclaves.keys())
 for c in claves:
    print(c, ":", palabrasclaves[c])

ventadequeso("Limburger", "Es muy liquido, sr.",
 "Realmente es muy muy liquido, sr.",
 cliente="Juan Garau",
 vendedor="Miguel Paez",
 puesto="Venta de Queso Argentino")

args = [3, 6]
list(range(*args))