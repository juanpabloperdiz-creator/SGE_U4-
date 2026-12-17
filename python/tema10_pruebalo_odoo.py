empresas = records.filtered(lambda p: p.is_company)
raise UserError(f'Empresas: {empresas.mapped("name")}')
