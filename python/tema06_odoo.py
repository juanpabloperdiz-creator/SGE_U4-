# 1) search_read devuelve una LISTA de DICCIONARIOS
datos = env['res.partner'].search_read([], ['name', 'email'], limit=3)
lineas = [f"{fila['name']} -> {fila['email']}" for fila in datos]

# 2) create recibe un DICCIONARIO con los valores
nuevo = env['res.partner'].create({'name': 'Contacto de prueba', 'email': 'prueba@fp.es'})
lineas.append(f'Creado el contacto con id {nuevo.id} (se deshará al mostrar el mensaje)')

raise UserError('\n'.join(lineas))
