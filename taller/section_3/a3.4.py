#Desarrollar un programa que solicite al usuario un número y genere su tabla de multiplicar del 1 al 10. Luego, debe preguntar si desea generar otra tabla, continuando este proceso hasta que el usuario decida salir.

while True:
    # 1. Solicitar el número al usuario
    try:
        numero = int(input("\n¿De qué número deseas ver la tabla de multiplicar?: "))
        
        print(f"\n--- Tabla del {numero} ---")
        
        # 2. Generar la tabla del 1 al 10 con un ciclo for
        for i in range(1, 11):
            resultado = numero * i
            print(f"{numero} x {i} = {resultado}")
            
        print("-" * 20)
        
    except ValueError:
        print("¡Error! Por favor ingresa un número entero válido.")
        continue

    # 3. Preguntar si desea continuar
    continuar = input("¿Deseas generar otra tabla? (s/n): ").lower()
    
    if continuar != 's':
        print("¡Gracias por usar el programa! Hasta pronto.")
        break