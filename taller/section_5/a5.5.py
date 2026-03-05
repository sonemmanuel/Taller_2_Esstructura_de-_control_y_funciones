#Implementar una función llamada factorial que calcula el factorial de un número usando recursión. La función debe recibir un número entero positivo y devolver su factorial. Incluir validación para números negativos.

def factorial(n):
    if n < 0:
        return "Error: El factorial no está definido para números negativos."
    
    if n == 0 or n == 1:
        return 1
    
    else:
        return n * factorial(n - 1)

print(f"Factorial de 5: {factorial(5)}")   
print(f"Factorial de 0: {factorial(0)}")   
print(f"Factorial de -3: {factorial(-3)}") 