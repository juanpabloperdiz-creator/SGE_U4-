import math
from datetime import date, timedelta

print(math.sqrt(81))
hoy = date(2027, 1, 12)
entrega = hoy + timedelta(days=30)
print(f'Entrada: {hoy} · Vence: {entrega}')
print(f'Días hasta la entrega: {(entrega - hoy).days}')
