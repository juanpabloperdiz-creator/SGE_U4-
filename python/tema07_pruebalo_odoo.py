es = env['res.partner'].search([('country_id.code', '=', 'ES')])
raise UserError(f'Contactos de España: {es.mapped("name")}')
