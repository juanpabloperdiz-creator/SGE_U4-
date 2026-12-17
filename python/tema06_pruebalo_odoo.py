datos = env['res.partner'].search_read([], ['name', 'phone'], limit=5)
raise UserError('\n'.join(f"{f['name']}: {f['phone']}" for f in datos))
