hoy = datetime.date.today()
raise UserError(f'Hoy: {hoy}\nDentro de 15 días: {hoy + datetime.timedelta(days=15)}')
