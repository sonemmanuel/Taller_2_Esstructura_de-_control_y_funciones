#Ejercicio 1.4 – Validador de contraseña segura: Implementar un sistema que valide la fortaleza de una contraseña. El usuario debe ingresar una contraseña y el algoritmo debe verificar que cumpla con los siguientes criterios: tener al menos 8 caracteres, contener al menos una letra mayúscula, un número y un carácter especial (!@#$%^&*). Informar específicamente qué criterios no se cumplen.

print("--- Validador de Contraseña ---")
password = input("Escribe tu contraseña: ")

# 1. Creamos variables para rastrear qué encontramos (empezamos en Falso)
tiene_ocho = len(password) >= 8
tiene_mayuscula = False
tiene_numero = False
tiene_especial = False

# 2. Definimos qué caracteres especiales queremos buscar
especiales = "!@#$%^&*"

# 3. Revisamos la contraseña letra por letra
for letra in password:
    if letra.isupper():
        tiene_mayuscula = True
    
    if letra.isdigit():
        tiene_numero = True
        
    if letra in especiales:
        tiene_especial = True

# 4. Mostramos los resultados
print("\nResultado del análisis:")

if tiene_ocho and tiene_mayuscula and tiene_numero and tiene_especial:
    print("✅ ¡Perfecto! Tu contraseña es segura.")
else:
    print("❌ Tu contraseña necesita mejorar:")
    
    # Si alguna variable sigue siendo False, avisamos al usuario
    if not tiene_ocho:
        print("- Debe tener al menos 8 caracteres")
    if not tiene_mayuscula:
        print("- Le falta una letra mayúscula")
    if not tiene_numero:
        print("- Le falta al menos un número")
    if not tiene_especial:
        print("- Le falta un carácter especial (!@#$%^&*)")

