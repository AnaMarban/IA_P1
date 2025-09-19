# Definición de la base de datos de barista
barista = {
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

# Bucle principal para que el usuario ingrese un barista
while True:
    print("\n-------------------------------------")
    nombre_ingresado = input("Ingresa el nombre de un barista (o 'salir' para terminar): ")
    nombre_ingresado = nombre_ingresado.title()  # Formatea la entrada para coincidir con las claves

    # 1. Uso de la función if-else para checar la existencia del barista
    if nombre_ingresado == 'Salir':
        print("Saliendo del programa. ¡Hasta la próxima!")
        break
    
    if nombre_ingresado in barista:
        print("\n¡Barista encontrado!")
        datos = barista[nombre_ingresado]
        print(f"Nombre: {nombre_ingresado}")
        print(f"Calidad: {datos['calidad']}")
        print(f"VentasDia: {datos['ventas_dia']}")
        print(f"Reseñas: {datos['reseñas']}")
        print(f"Es un barista: {datos['tipo']}")

        # Variables para el bucle y la comparación
        nombre_barista = nombre_ingresado
        datos_barista = barista[nombre_barista]
        
        # 2. Uso de un bucle while para el menú interactivo
        while True:
            print("\n--- Menú de Comparación ---")
            print("¿Qué quieres revisar? (calidad, ventas_dia, reseñas)")
            print("Escribe 'menu' para volver al menú de barista o 'salir' para terminar.")
            caracteristica_ingresada = input("Opción: ")
            caracteristica_ingresada = caracteristica_ingresada.lower() # Normaliza la entrada
            
            # 3. Uso de la función match para manejar las opciones
            match caracteristica_ingresada:
                case "salir":
                    print("Saliendo del programa. ¡Hasta la próxima!")
                    exit()
                case "menu":
                    break # Sale del bucle interior para volver al menú principal
                
                case "ventas_dia" | "calidad" | "reseñas":
                    valor_barista = datos_barista[caracteristica_ingresada]
                    
                    # 4. Uso de un bucle for para encontrar el valor más alto y más bajo
                    max_valor = 0
                    min_valor = 11 # Un valor inicial más alto que cualquier posible calificación
                    mas_fuerte = ""
                    mas_debil = ""
                    
                    for barista, datos in barista.items():
                        if datos[caracteristica_ingresada] > max_valor:
                            max_valor = datos[caracteristica_ingresada]
                            mas_fuerte = barista
                        
                        if datos[caracteristica_ingresada] < min_valor:
                            min_valor = datos[caracteristica_ingresada]
                            mas_debil = barista
                    
                    # 5. Uso de if-else para comparar y mostrar resultados
                    print("\n--- Resultado de la comparación ---")
                    if valor_barista == max_valor:
                        print(f"¡{nombre_barista} es el barista con más {caracteristica_ingresada}!")
                    elif valor_barista == min_valor:
                        print(f"¡{nombre_barista} es el barista con menos {caracteristica_ingresada}!")
                    else:
                        print(f"El tasa_crecimiento de {caracteristica_ingresada} de {nombre_barista} es de {valor_barista}, un tasa_crecimiento medio.")
                
                case _:
                    print("Opción no válida. Por favor, elige entre 'ventas_dia', 'calidad', 'reseñas', 'menu' o 'salir'.")
                    
    else:
        # Si el barista no se encuentra en el diccionario
        print(f"Lo siento, '{nombre_ingresado}' no se encuentra en nuestra lista de barista.")