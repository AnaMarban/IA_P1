# barista/clases.py

class Barista:
    def __init__(self, nombre, ventas_dia, calidad, clientes, reseñas, tasa_crecimiento):
        self.nombre = nombre
        self.ventas_dia = ventas_dia
        self.calidad = calidad
        self.clientes = clientes
        self.reseñas = reseñas
        self.tasa_crecimiento = tasa_crecimiento
    
    def alardear(self):
        print(f"El barista {self.nombre} está alardeando.")

    def atacar(self):
        print(f"El barista {self.nombre} está atacando con un movimiento básico.")

class BaristaTecnico(Barista):
    def __init__(self, nombre, ventas_dia, calidad, clientes, reseñas, tasa_crecimiento, especial):
        super().__init__(nombre, ventas_dia, calidad, clientes, reseñas, tasa_crecimiento)
        self.tipo = "Técnico"
        self.especial = especial
    
    def atacar(self):
        print(f"El barista {self.nombre} está atacando con su llave especial: '{self.especial}'!")
    
class BaristaRudo(Barista):
    def __init__(self, nombre, ventas_dia, calidad, clientes, reseñas, tasa_crecimiento, especial):
        super().__init__(nombre, ventas_dia, calidad, clientes, reseñas, tasa_crecimiento)
        self.tipo = "Rudo"
        self.especial = especial

    def atacar(self):
        print(f"El barista {self.nombre} ataca sin piedad con su jugada ilegal: '{self.especial}'!")