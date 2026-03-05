#Implementar una función llamada calcular_promedio que reciba una lista de números como parámetro y retorne el promedio de esos números. Incluir validación para listas vacías.

def calcular_promedio(numeros):
    if not numeros:
        return 0  
    suma_total = sum(numeros)
    cantidad_elementos = len(numeros)
    
    return suma_total / cantidad_elementos

print(f"Promedio normal: {calcular_promedio([10, 20, 30, 40])}")
print(f"Promedio lista vacía: {calcular_promedio([])}")