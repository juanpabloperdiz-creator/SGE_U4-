contactos = env['res.partner'].search([], limit=10)   # recordset de hasta 10 contactos
nombres = contactos.mapped('name')                    # lista de nombres

raise UserError(f'Hay {len(contactos)} contactos\n'
                f'Primero: {contactos[0].name}\n'
                f'Nombres: {nombres}')
