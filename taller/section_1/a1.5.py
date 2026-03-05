#Ejercicio 1.5 – Convertidor de unidades con menú: Desarrollar un convertidor de unidades con un menú interactivo que ofrezca tres opciones: 1. Convertir Celsius a Fahrenheit, 2. Convertir kilómetros a millas, 3. Convertir kilogramos a libras. El usuario debe seleccionar una opción, ingresar el valor a convertir y el programa mostrará el resultado con dos decimales.

# Mostramos las opciones al usuario
print("--- MI CONVERTIDOR ---")
print("1 - De Celsius a Fahrenheit")
print("2 - De Kilómetros a Millas")
print("3 - De Kilogramos a Libras")

# Pedimos la opción
opcion = input("¿Qué quieres hacer? (1, 2 o 3): ")

# --- OPCIÓN 1: TEMPERATURA ---
if opcion == "1":
    celsius = float(input("Escribe los grados Celsius: "))
    resultado = (celsius * 1.8) + 32
    print("El resultado es:", round(resultado, 2), "grados Fahrenheit")

# --- OPCIÓN 2: DISTANCIA ---
elif opcion == "2":
    km = float(input("Escribe los kilómetros: "))
    resultado = km * 0.62
    print("El resultado es:", round(resultado, 2), "millas")

# --- OPCIÓN 3: PESO ---
elif opcion == "3":
    kg = float(input("Escribe los kilogramos: "))
    resultado = kg * 2.20
    print("El resultado es:", round(resultado, 2), "libras")

# --- SI ELIGE CUALQUIER OTRA COSA ---
else:
    print("Esa opción no existe, intenta de nuevo.")