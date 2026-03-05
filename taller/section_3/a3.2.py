#Implementar un algoritmo que permita al usuario ingresar números de manera continua. El programa debe sumar todos los números ingresados hasta que el usuario ingrese el valor 0, momento en el cual mostrará la suma total acumulada.

# Inicializamos la variable que guardará el total
suma_total = 0

print("--- Sumadora Continua ---")
print("Introduce los números que quieras. Ingresa el 0 para terminar.")

# Iniciamos un ciclo infinito que romperemos manualmente
while True:
    numero = float(input("Ingresa un número: "))
    
    # Condición de salida
    if numero == 0:
        break
    
    # Acumulamos el valor
    suma_total += numero

print("-" * 25)
print(f"La suma total de los números ingresados es: {suma_total}")