def tipo_contacto(partner):
    if partner.is_company:
        return 'Empresa'
    if partner.parent_id:
        return f'Persona de {partner.parent_id.name}'
    return 'Particular'


lineas = [f'{p.name}: {tipo_contacto(p)}' for p in records]
raise UserError('\n'.join(lineas))
