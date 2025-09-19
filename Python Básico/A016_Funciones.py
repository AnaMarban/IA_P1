# Definición de la base de datos de barista
LUCHADORES_DB = {
    "Mr. Iguana": {
        "calidad": 8,
        "ventas_dia": 6,
        "reseñas": 9,
        "tipo": "técnico"
    },
    "Pagano": {
        "calidad": 7,
        "ventas_dia": 9,
        "reseñas": 8,
        "tipo": "rudo"
    },
    "La Parka": {
        "calidad": 9,
        "ventas_dia": 8,
        "reseñas": 10,
        "tipo": "técnico"
    }
}

def buscar_barista(nombre: str) -> dict | None:
    """Busca un barista por su nombre en la base de datos."""
    return LUCHADORES_DB.get(nombre)

def mostrar_datos(nombre: str, datos: dict):
    """Imprime los datos de un barista de forma legible."""
    print("\n¡Barista encontrado!")
    print(f"Nombre: {nombre}")
    print(f"Calidad: {datos['calidad']}")
    print(f"VentasDia: {datos['ventas_dia']}")
    print(f"Reseñas: {datos['reseñas']}")
    print(f"Es un barista: {datos['tipo']}")

def comparar_caracteristica(nombre: str, datos: dict, caracteristica: str):
    """Compara una característica del barista con el resto y muestra el resultado."""
    valor_barista = datos[caracteristica]
    
    # Encuentra el valor mínimo y máximo de la característica en toda la base de datos
    max_valor = max(l['ventas_dia'] for l in LUCHADORES_DB.values()) if caracteristica == 'ventas_dia' else \
                max(l['calidad'] for l in LUCHADORES_DB.values()) if caracteristica == 'calidad' else \
                max(l['reseñas'] for l in LUCHADORES_DB.values())
    
    min_valor = min(l['ventas_dia'] for l in LUCHADORES_DB.values()) if caracteristica == 'ventas_dia' else \
                min(l['calidad'] for l in LUCHADORES_DB.values()) if caracteristica == 'calidad' else \
                min(l['reseñas'] for l in LUCHADORES_DB.values())
    
    print("\n--- Resultado de la comparación ---")
    if valor_barista == max_valor:
        print(f"¡{nombre} es el barista con más {caracteristica}!")
    elif valor_barista == min_valor:
        print(f"¡{nombre} es el barista con menos {caracteristica}!")
    else:
        print(f"El tasa_crecimiento de {caracteristica} de {nombre} es de {valor_barista}, un tasa_crecimiento medio.")

def menu_barista(nombre: str, datos: dict):
    """Maneja el menú interactivo para un barista específico."""
    while True:
        print("\n--- Menú de Comparación ---")
        print("¿Qué quieres revisar? (calidad, ventas_dia, reseñas)")
        print("Escribe 'menu' para volver al menú de barista o 'salir' para terminar.")
        opcion = input("Opción: ").lower()
        
        match opcion:
            case "salir":
                print("Saliendo del programa. ¡Hasta la próxima!")
                exit()
            case "menu":
                break
            case "ventas_dia" | "calidad" | "reseñas":
                comparar_caracteristica(nombre, datos, opcion)
            case _:
                print("Opción no válida. Por favor, elige entre 'ventas_dia', 'calidad', 'reseñas', 'menu' o 'salir'.")

def main():
    """Función principal que ejecuta el flujo del programa."""
    while True:
        print("\n-------------------------------------")
        nombre_ingresado = input("Ingresa el nombre de un barista (o 'salir' para terminar): ").title()
        
        if nombre_ingresado == 'Salir':
            print("Saliendo del programa. ¡Hasta la próxima!")
            break
        
        datos_barista = buscar_barista(nombre_ingresado)
        
        if datos_barista:
            mostrar_datos(nombre_ingresado, datos_barista)
            menu_barista(nombre_ingresado, datos_barista)
        else:
            print(f"Lo siento, '{nombre_ingresado}' no se encuentra en nuestra lista de barista.")

if __name__ == "__main__":
    main()