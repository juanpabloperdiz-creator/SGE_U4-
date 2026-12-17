dominio = [('is_company', '=', True), ('email', '!=', False)]
empresas = env['res.partner'].search(dominio)

con_fp = env['res.partner'].search([('name', 'ilike', 'fp')])

raise UserError(f'Empresas con email: {empresas.mapped("name")}\n'
                f'Contactos que contienen «fp»: {con_fp.mapped("name")}')
