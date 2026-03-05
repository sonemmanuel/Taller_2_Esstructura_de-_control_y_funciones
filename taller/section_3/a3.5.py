#Crear un algoritmo que permita al usuario ingresar 10 números (que pueden repetirse) y luego muestre una lista sin elementos duplicados. Implementar la lógica de eliminación de duplicados usando ciclos y una lista auxiliar, sin utilizar funciones de conjuntos.

# 1. Crear la lista para almacenar los 10 números iniciales
numeros_originales = []

print("Por favor, ingresa 10 números:")

# Ciclo para solicitar los 10 números
for i in range(10):
    num = float(input(f"Número {i + 1}: "))
    numeros_originales.append(num)

# 2. Lógica para eliminar duplicados usando una lista auxiliar
lista_sin_duplicados = []

for n in numeros_originales:
    # Verificamos manualmente si el número ya existe en la lista auxiliar
    ya_existe = False
    for x in lista_sin_duplicados:
        if n == x:
            ya_existe = True
            break
    
    # Si después de revisar no se encontró, lo agregamos
    if not ya_existe:
        lista_sin_duplicados.append(n)

# 3. Mostrar resultados
print("\n--- Resultados ---")
print(f"Lista original: {numeros_originales}")
print(f"Lista sin duplicados: {lista_sin_duplicados}")