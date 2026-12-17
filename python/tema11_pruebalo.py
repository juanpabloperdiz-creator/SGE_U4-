def precio_final(precio, descuento=0):
    return round(precio * (1 - descuento) * 1.21, 2)


print(precio_final(100))
print(precio_final(100, 0.10))
