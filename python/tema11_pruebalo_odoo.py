def tiene_datos(partner):
    return bool(partner.email and partner.phone)


raise UserError('\n'.join(f'{p.name}: {tiene_datos(p)}' for p in records))
