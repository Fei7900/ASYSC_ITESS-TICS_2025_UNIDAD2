tel = {'jack': 4098, 'sape': 4139}
tel['guido'] = 4127
print(tel)

print(tel['jack'])
del tel['sape']
tel['irv'] = 4127
print(tel)

list(tel.keys())

sorted(tel.keys())

#condicionales booleanos

'guido' in tel

'jack' not in tel