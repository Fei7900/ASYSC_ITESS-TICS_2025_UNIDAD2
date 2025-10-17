def pedir_confirmación(prompt, reintentos=4, queja='Si o no, por favor!'):
    while True:
        ok = input(prompt)
        if ok in('s','S','si','Si','SI'):
            return True
        if ok in('n','N','no','No','NO'):
            return False
        reintentos = reintentos -1
        if reintentos < 0:
            raise OSError('usuario duro')
        print(queja)



pedir_confirmación('¿Seguro que quieres salir?')