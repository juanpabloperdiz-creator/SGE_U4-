punto = (40.41, -3.70)            # una tupla: latitud, longitud
latitud, longitud = punto         # «desempaquetar»
print(f'Latitud {latitud}, longitud {longitud}')

condicion = ('ciudad', '=', 'Madrid')
campo, operador, valor = condicion
print(f'Busca registros donde {campo} {operador} {valor}')
