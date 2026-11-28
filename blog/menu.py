from blog.datos import autor_predeterminado_data, estados_post
from blog.modelos import Autor


def mostrar_menu():
    """Muestra el menú principal y retorna la opción ingresada."""
    print("\n--- MENU DEL BLOG ---")
    print("1. Ver todos los posts")
    print("2. Buscar por titulo")
    print("3. Filtrar por tag")
    print("4. Crear nuevo post")
    print("5. Validar posts")
    print("6. Guardar posts en JSON")
    print("7. Salir")
    return input("Seleccione una opcion: ").strip()


def solicitar_termino_busqueda():
    return input("Ingrese palabra o parte del titulo: ")


def solicitar_tag_busqueda():
    return input("Ingrese la etiqueta a buscar: ")


def solicitar_datos_nuevo_post():
    """Pide los datos por consola y construye un objeto Autor y los datos del Post."""
    print("\n--- CREAR NUEVO POST ---")
    titulo = input("Título: ").strip()
    contenido = input("Contenido: ").strip()

    nombre_autor = input(f"Nombre del autor [{autor_predeterminado_data['nombre']}]: ").strip()
    if not nombre_autor:
        autor = Autor.from_dict(autor_predeterminado_data)
    else:
        bio_autor = input("Bio del autor (opcional): ").strip()
        especialidad = input("Especialidad del autor (opcional): ").strip()
        autor = Autor(
            nombre=nombre_autor,
            bio=bio_autor,
            especialidad=especialidad,
        )

    tags_raw = input("Tags separados por coma (ej. Alternadores, Bateria): ").strip()
    tags = [t.strip() for t in tags_raw.split(",") if t.strip()]

    print(f"Estados disponibles: {', '.join(estados_post)}")
    estado = input("Estado [borrador]: ").strip().lower()
    if not estado:
        estado = "borrador"

    return {
        "titulo": titulo,
        "contenido": contenido,
        "autor": autor,
        "tags": tags,
        "estado": estado,
    }