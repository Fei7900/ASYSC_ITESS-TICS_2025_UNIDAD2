from collections import deque
queue = deque(["Eric", "John", "Michael"])
queue.append("Terry")
queue.append("Graham")
queue.popleft()
queue.popleft()
print(queue)


#Compresion de listas
cuadrados = [x**2 for x in range(10)]
print(cuadrados)
preguntas = ['nombre', 'objetivo', 'color favorito']
respuestas = ['lancelot', 'el santo grial', 'azul']
for p, r in zip(preguntas, respuestas):
 
    print('Cual es tu {0}? {1}.'.format(p, r))

for i in reversed(range(1, 10, 2)):
    print(i)