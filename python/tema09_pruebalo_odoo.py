# ¡ATENCIÓN! Este código SÍ guarda cambios.
# Selecciona solo tu contacto «Prueba · <tu apellido>».
for p in records:
    p.message_post(body=f'Revisado por {user.name}')
action = {'type': 'ir.actions.client', 'tag': 'display_notification',
          'params': {'message': 'Hecho', 'type': 'success'}}
