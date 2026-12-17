n = env['res.partner'].search_count([('is_company', '=', False)])
raise UserError(f'Contactos que no son empresa: {n}')
