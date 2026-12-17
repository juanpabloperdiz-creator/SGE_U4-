cliente = records[0]              # el primer contacto seleccionado
nombre = cliente.name             # texto (str)
email = cliente.email             # texto, o False si está vacío
es_empresa = cliente.is_company   # True / False (bool)
identificador = cliente.id        # número entero (int)

raise UserError(f'Nombre: {nombre}\nEmail: {email}\nEmpresa: {es_empresa}\nId: {identificador}')
