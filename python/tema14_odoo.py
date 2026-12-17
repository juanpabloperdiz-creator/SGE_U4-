# datetime ya está disponible: no hace falta (ni se puede) importarlo
hoy = datetime.date.today()
limite = hoy - datetime.timedelta(days=30)
recientes = env['res.partner'].search_count([('create_date', '>=', str(limite))])

raise UserError(f'Hoy es {hoy}\nContactos creados en los últimos 30 días: {recientes}')
