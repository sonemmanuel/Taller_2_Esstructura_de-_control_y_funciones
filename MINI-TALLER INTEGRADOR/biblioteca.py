#Descripción del sistema: Desarrollar un programa completo en Python para gestionar los libros de una biblioteca, aplicando todos los conceptos aprendidos en las secciones anteriores. El sistema debe permitir realizar operaciones básicas de mantenimiento de un catálogo bibliográfico.

#Estructura de datos: Utilizar una lista de diccionarios para almacenar la información de los libros. Cada libro debe contener: id (numérico autoincremental), título, autor, año de publicación y estado de disponibilidad (Verdadero/Falso).

#Funciones principales: o agregar_libro(): Permite registrar un nuevo libro validando que el año sea numérico y mayor a 1900. o mostrar_libros(): Muestra todos los libros en formato legible: "ID: 1 - 'Cien años de soledad' (Gabriel García Márquez, 1967) [Disponible]" o buscar_libro(): Permite buscar libros por título o autor, mostrando coincidencias parciales. o prestar_libro(id): Cambia el estado de disponibilidad a False si el libro existe y está disponible. o devolver_libro(id): Cambia el estado de disponibilidad a True. o eliminar_libro(id): Elimina un libro solo si no está prestado actualmente. o menu_principal(): Implementa un menú interactivo con las opciones anteriores utilizando while para repetir hasta que se seleccione salir.

#Funciones adicionales desafiantes: o libros_por_autor(autor): Lista todos los libros de un autor específico. o estadisticas(): Muestra estadísticas del sistema: cantidad total de libros, libros disponibles y libros prestados. o exportar_a_txt(): Guarda todos los libros en un archivo de texto llamado "biblioteca.txt".

biblioteca = []

ultimo_id = 0

def agregar_libro():
    global ultimo_id
    titulo = input("Ingrese el título del libro: ")
    autor = input("Ingrese el autor del libro: ")
    año_publicacion = input("Ingrese el año de publicación del libro: ")
    
    if not año_publicacion.isdigit() or int(año_publicacion) <= 1900:
        print("Error: El año de publicación debe ser un número mayor a 1900.")
        return
    
    ultimo_id += 1
    nuevo_libro = {
        "id": ultimo_id,
        "titulo": titulo,
        "autor": autor,
        "año de publicación": int(año_publicacion),
        "disponibilidad": True
    }
    biblioteca.append(nuevo_libro)
    print(f"Libro '{titulo}' agregado exitosamente con ID: {ultimo_id}.")

def mostrar_libros():
    if not biblioteca:
        print("No hay libros en la biblioteca.")
        return 
    
    for libro in biblioteca:
        estado = "Disponible" if libro["disponibilidad"] else "Prestado"
        print(f"ID: {libro['id']} - '{libro['titulo']}' ({libro['autor']}, {libro['año de publicación']}) [{estado}]")

def buscar_libro():
    criterio = input("Ingrese el título o autor para buscar: ").lower()
    resultados = [libro for libro in biblioteca if criterio in libro["titulo"].lower() or criterio in libro["autor"].lower()]
    
    if resultados:
        for libro in resultados:
            estado = "Disponible" if libro["disponibilidad"] else "Prestado"
            print(f"ID: {libro['id']} - '{libro['titulo']}' ({libro['autor']}, {libro['año de publicación']}) [{estado}]")
    else:
        print("No se encontraron coincidencias.")

def prestar_libro(id_libro):
    for libro in biblioteca:
        if libro["id"] == id_libro:
            if libro["disponibilidad"]:
                libro["disponibilidad"] = False
                print(f"Libro '{libro['titulo']}' prestado exitosamente.")
            else:
                print(f"El libro '{libro['titulo']}' ya está prestado.")
            return
    print("ID no encontrado.")

def devolver_libro(id_libro):
    for libro in biblioteca:
        if libro["id"] == id_libro:
            if not libro["disponibilidad"]:
                libro["disponibilidad"] = True
                print(f"Libro '{libro['titulo']}' devuelto exitosamente.")
            else:
                print(f"El libro '{libro['titulo']}' ya está en sala.")
            return
    print("ID no encontrado.")

def eliminar_libro(id_libro):
    for libro in biblioteca:
        if libro["id"] == id_libro:
            if libro["disponibilidad"]:
                biblioteca.remove(libro)
                print(f"Libro eliminado correctamente.")
            else:
                print("No se puede eliminar un libro que está prestado.")
            return
    print("ID no encontrado.")

# --- FUNCIONES ADICIONALES ---

def estadisticas():
    total = len(biblioteca)
    disponibles = sum(1 for l in biblioteca if l["disponibilidad"])
    prestados = total - disponibles
    print(f"\n--- Estadísticas ---")
    print(f"Total de libros: {total}")
    print(f"Disponibles: {disponibles}")
    print(f"Prestados: {prestados}")

def exportar_a_txt():
    try:
        with open("biblioteca.txt", "w", encoding="utf-8") as f:
            for l in biblioteca:
                estado = "Disponible" if l["disponibilidad"] else "Prestado"
                f.write(f"ID: {l['id']} - {l['titulo']} ({l['autor']}) [{estado}]\n")
        print("Datos exportados a 'biblioteca.txt'.")
    except Exception as e:
        print(f"Error al exportar: {e}")

def menu_principal():
    while True:
        print("\n--- GESTIÓN DE BIBLIOTECA ---")
        print("1. Agregar libro\n2. Mostrar libros\n3. Buscar libro\n4. Prestar libro")
        print("5. Devolver libro\n6. Eliminar libro\n7. Estadísticas\n8. Exportar a TXT\n9. Salir")
        
        opcion = input("Seleccione una opción: ")
        
        try:
            if opcion == "1": agregar_libro()
            elif opcion == "2": mostrar_libros()
            elif opcion == "3": buscar_libro()
            elif opcion in ["4", "5", "6"]:
                id_sel = int(input("Ingrese el ID del libro: "))
                if opcion == "4": prestar_libro(id_sel)
                elif opcion == "5": devolver_libro(id_sel)
                elif opcion == "6": eliminar_libro(id_sel)
            elif opcion == "7": estadisticas()
            elif opcion == "8": exportar_a_txt()
            elif opcion == "9": break
            else: print("Opción no válida.")
        except ValueError:
            print("Error: Por favor ingrese un número válido para el ID.")

if __name__ == "__main__":
    menu_principal()