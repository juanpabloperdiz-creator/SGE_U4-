precios = [12.5, 299.0, 45.0, 899.0, 19.99]
caros = [p for p in precios if p > 100]
con_iva = [round(p * 1.21, 2) for p in precios]
ordenados = sorted(precios, key=lambda p: -p)   # de mayor a menor

print(caros)
print(con_iva)
print(ordenados)
