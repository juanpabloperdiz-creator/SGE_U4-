class Movil:
    def __init__(self, marca, modelo, precio):
        self.marca, self.modelo, self.precio = marca, modelo, precio

    def con_iva(self):
        return round(self.precio * 1.21, 2)


class MovilReacondicionado(Movil):
    def con_iva(self):
        return round(super().con_iva() * 0.80, 2)


print(Movil('Apple', 'iPhone 13', 500).con_iva())
print(MovilReacondicionado('Apple', 'iPhone 13', 500).con_iva())
