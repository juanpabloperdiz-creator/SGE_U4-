def dividir(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print('No se puede dividir entre cero')
        return 0


print(dividir(10, 2))
print(dividir(10, 0))

try:
    unidades = int('tres')
except ValueError as error:
    print(f'Dato no válido: {error}')
