#Desarrollar un sistema que convierta una calificación numérica (0-100) a su equivalente en letras según la siguiente escala: A (90-100), B (80-89), C (70-79), D (60-69), F (0-59). Validar que la nota ingresada esté dentro del rango permitido.

def convertir_calificacion():
    try:
        # 1. Entrada de datos
        nota = float(input("Introduce la calificación numérica (0-100): "))

        # 2. Validación de rango
        if nota < 0 or nota > 100:
            print("Error: La calificación debe estar entre 0 y 100.")
            return

        # 3. Clasificación según la escala
        if nota >= 90:
            letra = 'A'
        elif nota >= 80:
            letra = 'B'
        elif nota >= 70:
            letra = 'C'
        elif nota >= 60:
            letra = 'D'
        else:
            letra = 'F'

        print(f"La calificación equivalente es: {letra}")

    except ValueError:
        print("Error: Entrada no válida. Por favor, introduce un número.")

# Ejecutar el conversor
convertir_calificacion()