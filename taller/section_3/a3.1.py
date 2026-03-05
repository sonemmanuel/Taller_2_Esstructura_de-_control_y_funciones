#Crear un programa que solicite al usuario un número entero positivo N y muestre todos los números pares desde 1 hasta N utilizando un ciclo for.

# Solicitar el número al usuario
n = int(input("Introduce un número entero positivo: "))

print(f"Números pares desde 1 hasta {n}:")

# Usamos un ciclo for con la función range
# range(inicio, fin + 1) para que incluya el número N
for i in range(1, n + 1):
    if i % 2 == 0:
        print(i)