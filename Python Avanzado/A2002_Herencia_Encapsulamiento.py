class Barista:
    # Constructor de la clase base.
    def __init__(self, nombre, ventas_dia, calidad, clientes, reseñas, tasa_crecimiento):
        self.nombre = nombre
        self.ventas_dia = ventas_dia
        self.calidad = calidad
        self.clientes = clientes
        self.reseñas = reseñas
        self.tasa_crecimiento = tasa_crecimiento
    
    # Método para "alardear"
    def alardear(self):
        print(f"El barista {self.nombre} está alardeando.")

    # Método para "atacar"
    def atacar(self):
        print(f"El barista {self.nombre} está atacando.")

class BaristaTecnico(Barista):
    # La clase hereda de Barista.
    def __init__(self, nombre, ventas_dia, calidad, clientes, reseñas, tasa_crecimiento, especial):
        # Llama al constructor de la clase padre (Barista) para heredar sus atributos.
        super().__init__(nombre, ventas_dia, calidad, clientes, reseñas, tasa_crecimiento)
        self.tipo = "Técnico"
        self.especial = especial

class BaristaRudo(Barista):
    # La clase hereda de Barista.
    def __init__(self, nombre, ventas_dia, calidad, clientes, reseñas, tasa_crecimiento, especial):
        # Llama al constructor de la clase padre (Barista) para heredar sus atributos.
        super().__init__(nombre, ventas_dia, calidad, clientes, reseñas, tasa_crecimiento)
        self.tipo = "Rudo"
        self.especial = especial

# Crear una instancia de cada subclase
barista_tecnico = BaristaTecnico("El Santo", 9, 9, 8, 10, 95, "La de a caballo")
barista_rudo = BaristaRudo("El Cavernícola Galindo", 10, 7, 7, 9, 90, "El nudo ciego")

# Mostrar los datos en pantalla
print("--- Datos del barista técnico ---")
print(f"Nombre: {barista_tecnico.nombre}")
print(f"Tipo: {barista_tecnico.tipo}")
print(f"Cafés especial: {barista_tecnico.especial}")

print("\n--- Datos del barista rudo ---")
print(f"Nombre: {barista_rudo.nombre}")
print(f"Tipo: {barista_rudo.tipo}")
print(f"Cafés especial: {barista_rudo.especial}")