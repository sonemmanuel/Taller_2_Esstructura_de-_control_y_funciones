correo = str(input("Ingrese el correo electrónico: "))
caracteres = []

for caracter in correo:
    i = list(caracter)
    caracteres.append(i)
    

if ["@"] in caracteres and ["."] in caracteres:
    print(f"El arroba y el punto si esta en {correo}")
else:
    print(f"El arroba o el punto no esta en {correo}")