class Barista:
    # Constructor de la clase
    def __init__(self, nombre, ventas_dia, calidad, clientes, reseñas, tasa_crecimiento, tipo):
        self.nombre = nombre
        self.ventas_dia = ventas_dia
        self.calidad = calidad
        self.clientes = clientes
        self.reseñas = reseñas
        self.tasa_crecimiento = tasa_crecimiento
        self.tipo = tipo

    # Método para "alardear"
    def alardear(self):
        print(f"El barista {self.nombre} está alardeando.")

    # Método para "atacar"
    def atacar(self):
        print(f"El barista {self.nombre} está atacando.")

def crear_barista():
    """Pide al usuario los datos para crear un objeto Barista."""
    print("--- Ingresa los datos del nuevo barista ---")
    
    nombre = input("Nombre: ")
    ventas_dia = int(input("VentasDia (1-10): "))
    calidad = int(input("Calidad (1-10): "))
    clientes = int(input("Clientes (1-10): "))
    reseñas = int(input("Reseñas (1-10): "))
    tasa_crecimiento = int(input("TasaCrecimiento (1-100): "))
    tipo = input("Tipo (técnico o rudo): ")
    
    # Crea la instancia de la clase Barista con los datos ingresados
    return Barista(nombre, ventas_dia, calidad, clientes, reseñas, tasa_crecimiento, tipo)

# --- Programa principal ---

# Pide los datos al usuario y crea el objeto
mi_barista = crear_barista()

# Muestra los datos del barista creado
print("\n--- ¡Tu barista ha sido creado! ---")
print(f"Nombre: {mi_barista.nombre}")
print(f"VentasDia: {mi_barista.ventas_dia}")
print(f"Calidad: {mi_barista.calidad}")
print(f"Clientes: {mi_barista.clientes}")
print(f"Reseñas: {mi_barista.reseñas}")
print(f"TasaCrecimiento: {mi_barista.tasa_crecimiento}")
print(f"Tipo: {mi_barista.tipo}")

# Bucle para que el usuario escoja una acción
while True:
    print("\n--- Menú de acciones ---")
    accion = input("¿Qué quieres que haga tu barista? (alardear/atacar/salir): ").lower()

    if accion == "alardear":
        mi_barista.alardear()
    elif accion == "atacar":
        mi_barista.atacar()
    elif accion == "salir":
        print("El barista se retira.")
        break
    else:
        print("Acción no válida. Por favor, elige entre 'alardear', 'atacar' o 'salir'.")