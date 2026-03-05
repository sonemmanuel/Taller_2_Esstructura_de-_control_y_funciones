#Tomar el menú de calculadora desarrollado en ejercicios anteriores y refactorizarlo, convirtiendo cada operación matemática en una función separada. El menú principal debe llamar a estas funciones según la opción seleccionada.

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Error: No se puede dividir por cero."
    return a / b


def menu_calculadora():
    while True:
        print("\n--- CALCULADORA REFACTORIZADA ---")
        print("1. Sumar")
        print("2. Restar")
        print("3. Multiplicar")
        print("4. Dividir")
        print("5. Salir")
        
        opcion = input("Selecciona una opción (1-5): ")
        
        if opcion == "5":
            print("¡Hasta luego!")
            break
            
        if opcion in ["1", "2", "3", "4"]:
            try:
                n1 = float(input("Ingresa el primer número: "))
                n2 = float(input("Ingresa el segundo número: "))
                
                if opcion == "1":
                    print(f"Resultado: {sumar(n1, n2)}")
                elif opcion == "2":
                    print(f"Resultado: {restar(n1, n2)}")
                elif opcion == "3":
                    print(f"Resultado: {multiplicar(n1, n2)}")
                elif opcion == "4":
                    print(f"Resultado: {dividir(n1, n2)}")
            except ValueError:
                print("Error: Por favor, ingresa números válidos.")
        else:
            print("Opción no válida, intenta de nuevo.")


if __name__ == "__main__":
    menu_calculadora()