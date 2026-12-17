class Cliente:
    def __init__(self, nombre, ventas):
        self.nombre = nombre
        self.ventas = ventas

    def total(self):
        return sum(self.ventas)

    def descripcion(self):
        return f'{self.nombre}: {self.total():.2f} €'


class ClienteEmpresa(Cliente):            # hereda de Cliente
    def total(self):
        return super().total() * 1.10     # reutiliza el del padre y lo amplía


ana = Cliente('Ana Ruiz', [120.0, 80.5])
reparalia = ClienteEmpresa('Reparalia S.L.', [460.0])
print(ana.descripcion())
print(reparalia.descripcion())
