#Dada una lista predefinida de nombres, crear un programa que permita al usuario buscar un nombre específico. El algoritmo debe recorrer la lista e indicar si el nombre se encuentra o no en ella, mostrando su posición en caso afirmativo.

# Lista predefinida de nombres
nombres = ["Ana", "Pedro", "Lucía", "Carlos", "Juan", "Sofía", "Miguel"]

# Solicitar el nombre a buscar
busqueda = input("Ingrese el nombre que desea buscar: ")

# Variable para rastrear si lo encontramos
encontrado = False

# Recorremos la lista usando enumerate para obtener el índice (posición)
for indice, nombre in enumerate(nombres):
    # Comparamos convirtiendo ambos a minúsculas para evitar errores de formato
    if nombre.lower() == busqueda.lower():
        print(f"¡Encontrado! El nombre '{nombre}' está en la posición {indice}.")
        encontrado = True
        break  # Detenemos la búsqueda al encontrar la primera coincidencia

if not encontrado:
    print(f"Lo siento, el nombre '{busqueda}' no se encuentra en la lista.")