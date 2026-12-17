lineas = []
for p in records:
    if p.phone:
        lineas.append(f'{p.name}: tiene teléfono')
    else:
        lineas.append(f'{p.name}: sin teléfono')
raise UserError('\n'.join(lineas))
