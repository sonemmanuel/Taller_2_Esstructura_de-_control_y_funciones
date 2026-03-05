#Crear una función llamada saludar que reciba dos parámetros: nombre y hora del día. La función debe retornar un saludo apropiado según la hora: "Buenos días [nombre]" (5-12), "Buenas tardes [nombre]" (13-19), "Buenas noches [nombre]" (20-4).

def saludar(nombre, hora):
    
    if 5 <= hora <= 12:
        return f"Buenos días, {nombre}"
    
    elif 13 <= hora <= 19:
        return f"Buenas tardes, {nombre}"
    elif (20 <= hora <= 23) or (0 <= hora <= 4):
        return f"Buenas noches, {nombre}"
    
    else:
        return "Hora no válida"

print(saludar("Elena", 8))   
print(saludar("Carlos", 15)) 
print(saludar("Sofía", 22))  
print(saludar("Luis", 2))   