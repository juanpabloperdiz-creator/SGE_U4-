email = '  juanpablo.perdiz@gmail.com '
limpio = email.strip().lower()
usuario, dominio = limpio.split('@')

print(limpio)
print(f'Usuario: {usuario} · Dominio: {dominio}')
print(f'Longitud: {len(limpio)}')
print(f"¿Es de FixPoint? {'fixpoint' in dominio}")
