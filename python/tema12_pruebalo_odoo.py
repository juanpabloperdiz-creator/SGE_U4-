sin_email = records.filtered(lambda p: not p.email)
if sin_email:
    raise UserError(f'Completa el email de: {", ".join(sin_email.mapped("name"))}')
raise UserError('Todos los seleccionados tienen email')
