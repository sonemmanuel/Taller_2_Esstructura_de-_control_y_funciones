#Cree una función llamada es_palindromo que reciba un texto como parámetro y retorne True si es un palíndromo (se lee igual al derecho y al revés) o False en caso contrario. La función debe ignorar espacios, mayúsculas/minúsculas y signos de puntuación.

import string

def es_palindromo(texto):
    texto_limpio = texto.lower()
    
    texto_limpio = "".join(caracter for caracter in texto_limpio if caracter.isalnum())
    
    return texto_limpio == texto_limpio[::-1]

# Pruebas de funcionamiento:
print(f"¿'Radar' es palíndromo?: {es_palindromo('Radar')}") 
print(f"¿'Anita lava la tina'?: {es_palindromo('Anita lava la tina')}") 
print(f"¿'Python' es palíndromo?: {es_palindromo('Python')}") 
print(f"¿'Aman a Panamá'?: {es_palindromo('Aman a Panamá')}") 