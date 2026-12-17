# ¡ATENCIÓN! Este código SÍ guarda cambios.
# Selecciona solo tu contacto «Prueba · <tu apellido>».
revisados = 0
for partner in records:
    partner.message_post(body='Ficha revisada desde Python')   # nota en el historial
    if not partner.phone:
        partner.write({'comment': 'Pendiente: pedir teléfono'})   # SÍ se guarda
    revisados += 1

action = {
    'type': 'ir.actions.client',
    'tag': 'display_notification',
    'params': {'title': 'Laboratorio Python',
               'message': f'{revisados} contactos revisados',
               'type': 'success'},
}
