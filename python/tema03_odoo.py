Partner = env['res.partner']
total = Partner.search_count([])
empresas = Partner.search_count([('is_company', '=', True)])
porcentaje = empresas / total * 100

raise UserError(f'Contactos: {total}\nEmpresas: {empresas}\nPorcentaje de empresas: {porcentaje:.1f} %')
