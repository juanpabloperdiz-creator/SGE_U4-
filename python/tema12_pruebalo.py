texto = '12,5'
try:
    valor = float(texto)
except ValueError:
    valor = float(texto.replace(',', '.'))
print(valor)
