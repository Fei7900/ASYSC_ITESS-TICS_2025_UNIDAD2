#itearcion sobre diccionario
caballeros = {'gallahad': 'el puro', 'robin': 'el valiente'}
for k, v in caballeros.items():
    print(k, v)


#itearción sobre secuencia
for i, v in enumerate(['ta', 'te', 'ti']):
    print(i, v)

#iteracion sobre dos o mas secuencias
preguntas = ['nombre', 'objetivo', 'color favorito']
respuestas = ['lancelot', 'el santo grial', 'azul']
for p, r in zip(preguntas, respuestas):
    print('Cual es tu {0}? {1}.'.format(p, r))
