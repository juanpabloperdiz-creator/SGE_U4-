# Selecciona un contacto que tenga email
cliente = records[0]
raise UserError(f'Dominio: {cliente.email.split("@")[1]}')
