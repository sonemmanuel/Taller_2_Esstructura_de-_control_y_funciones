#Crear un simulador de descuentos que solicite al usuario su categoría (A, B, C) y el monto de compra. Aplicar los siguientes descuentos según categoría: A=20%, B=15%, C=10%. Para cualquier otra categoría no aplicar descuento. Mostrar el monto final a pagar y la cantidad ahorrada.

def simulador_descuentos():
    print("--- Sistema de Simulación de Descuentos ---")
    
    # 1. Entrada de datos
    try:
        monto_original = float(input("Introduce el monto de la compra: "))
        if monto_original < 0:
            print("Error: El monto no puede ser negativo.")
            return

        categoria = input("Introduce tu categoría (A, B, C): ").upper()

        # 2. Determinación del porcentaje de descuento
        if categoria == 'A':
            porcentaje = 0.20  # 20%
        elif categoria == 'B':
            porcentaje = 0.15  # 15%
        elif categoria == 'C':
            porcentaje = 0.10  # 10%
        else:
            porcentaje = 0.00  # Sin descuento para otras categorías
            print("Categoría no sujeta a descuentos.")

        # 3. Cálculos
        ahorro = monto_original * porcentaje
        monto_final = monto_original - ahorro

        # 4. Mostrar resultados
        print("-" * 30)
        print(f"Monto Original: ${monto_original:.2f}")
        print(f"Categoría aplicada: {categoria}")
        print(f"Ahorro total: ${ahorro:.2f} ({int(porcentaje * 100)}%)")
        print(f"Monto final a pagar: ${monto_final:.2f}")
        print("-" * 30)

    except ValueError:
        print("Error: Por favor, ingresa un monto numérico válido.")

# Ejecutar el simulador
simulador_descuentos()  