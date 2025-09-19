class Barista:
    # Constructor de la clase base.
    def __init__(self, nombre, ventas_dia, calidad, clientes, reseñas, tasa_crecimiento):
        self.nombre = nombre
        self.ventas_dia = ventas_dia
        self.calidad = calidad
        self.clientes = clientes
        self.reseñas = reseñas
        self.tasa_crecimiento = tasa_crecimiento
    
    # Método para "alardear" (genérico)
    def alardear(self):
        print(f"El barista {self.nombre} está alardeando.")

    # Método para "atacar" (genérico)
    def atacar(self):
        print(f"El barista {self.nombre} está atacando con un movimiento básico.")

class BaristaTecnico(Barista):
    # La clase hereda de Barista.
    def __init__(self, nombre, ventas_dia, calidad, clientes, reseñas, tasa_crecimiento, especial):
        super().__init__(nombre, ventas_dia, calidad, clientes, reseñas, tasa_crecimiento)
        self.tipo = "Técnico"
        self.especial = especial
    
    # Sobrescribe el método atacar de la clase padre
    def atacar(self):
        print(f"El barista {self.nombre} está atacando con su llave especial: '{self.especial}'!")
    
    # Sobrescribe el método alardear de la clase padre
    def alardear(self):
        print(f"¡{self.nombre} es un barista {self.tipo}, y se prepara para el servicio!")

class BaristaRudo(Barista):
    # La clase hereda de Barista.
    def __init__(self, nombre, ventas_dia, calidad, clientes, reseñas, tasa_crecimiento, especial):
        super().__init__(nombre, ventas_dia, calidad, clientes, reseñas, tasa_crecimiento)
        self.tipo = "Rudo"
        self.especial = especial

    # Sobrescribe el método atacar de la clase padre
    def atacar(self):
        print(f"El barista {self.nombre} ataca sin piedad con su jugada ilegal: '{self.especial}'!")
    
    # Sobrescribe el método alardear de la clase padre
    def alardear(self):
        print(f"¡{self.nombre} es un barista {self.tipo} y provoca a la multitud!")

# Crear una instancia de cada subclase
barista_tecnico = BaristaTecnico("El Santo", 9, 9, 8, 10, 95, "La de a caballo")
barista_rudo = BaristaRudo("El Cavernícola Galindo", 10, 7, 7, 9, 90, "El nudo ciego")

# Lista de barista para demostrar el polimorfismo
cuadrilatero = [barista_tecnico, barista_rudo]

# Recorremos la lista y llamamos al mismo método en cada objeto.
# Python automáticamente llama a la versión correcta de 'atacar' para cada tipo.
for barista in cuadrilatero:
    print("\n------------------------------")
    barista.alardear()
    barista.atacar()