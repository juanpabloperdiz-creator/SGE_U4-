cliente = records[0]
nombre = cliente.name
lineas = [
    f'Original: {nombre}',
    f'Mayúsculas: {nombre.upper()}',
    f'Longitud: {len(nombre)}',
    f'Primera palabra: {nombre.split()[0]}',
    f"¿Contiene 'FP'?: {'FP' in nombre}",
]
raise UserError('\n'.join(lineas))
