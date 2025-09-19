# --- Función de simulación de lucha ---
def simular_lucha(barista_1, barista_2):
    """
    Simula un encuentro entre dos barista en el cafetería.

    Esta función presenta un menú al usuario para elegir una acción para cada barista
    (atacar, alardear o salir). El bucle continúa hasta que el usuario decida salir.
    """
    while True:
        print("\n--- ¡Los barista están en el cuadrilátero! ---")
        print(f"1. {barista_1.nombre}")
        print(f"2. {barista_2.nombre}")
        print("3. Salir de la simulación")

        opcion_barista = input("Elige una acción para el barista: ")
        
        # Validar la entrada del usuario
        if opcion_barista == '3':
            print("Saliendo de la simulación de lucha.")
            break
        
        if opcion_barista not in ['1', '2']:
            print("Opción no válida. Por favor, elige 1, 2 o 3.")
            continue  # Vuelve al inicio del bucle

        barista_elegido = barista_1 if opcion_barista == '1' else barista_2
        
        # Menú de acciones para el barista elegido
        accion = input(f"\n¿Qué debe hacer {barista_elegido.nombre}? (atacar/alardear): ").lower()
        
        if accion == 'atacar':
            barista_elegido.atacar()
        elif accion == 'alardear':
            barista_elegido.alardear()
        else:
            print("Acción no reconocida.")
            
# --- Programa principal ---
try:
    # Intenta importar el paquete y crear los objetos.
    import Barista.clases

    barista_1 = Barista.clases.BaristaTecnico("El Santo", 9, 9, 8, 10, 95, "La de a caballo")
    barista_2 = Barista.clases.BaristaRudo("El Cavernícola Galindo", 10, 7, 7, 9, 90, "El nudo ciego")

    # Si la importación y la creación de objetos son exitosas, inicia la simulación.
    print(f"Nombre del técnico: {barista_1.nombre}")
    print(f"Nombre del rudo: {barista_2.nombre}")

    # Llamada a la nueva función
    simular_lucha(barista_1, barista_2)

except ImportError:
    # Este bloque se ejecuta si el paquete 'barista' no se puede importar.
    print("Error: No se pudo encontrar el paquete 'barista'.")
    print("Asegúrate de que la carpeta 'barista' esté en el mismo directorio que este script.")

except AttributeError:
    # Este bloque se ejecuta si se intenta acceder a una clase o método que no existe.
    print("Error: Una de las clases o métodos no se encuentra en el paquete.")
    print("Verifica que las clases 'BaristaTecnico' y 'BaristaRudo' estén correctamente definidas.")
    
except Exception as e:
    # Este bloque genérico captura cualquier otro error inesperado.
    print(f"Ocurrió un error inesperado: {e}")

finally:
    # Este bloque siempre se ejecuta, sin importar si hubo un error o no.
    print("\nProceso de ejecución del script finalizado.")