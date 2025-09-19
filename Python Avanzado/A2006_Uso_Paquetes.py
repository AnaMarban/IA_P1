import Barista.clases

barista_1 = Barista.clases.BaristaTecnico("El Santo", 9, 9, 8, 10, 95, "La de a caballo")
barista_2 = Barista.clases.BaristaRudo("El Cavernícola Galindo", 10, 7, 7, 9, 90, "El nudo ciego")

print(f"Nombre del técnico: {barista_1.nombre}")
barista_2.atacar()