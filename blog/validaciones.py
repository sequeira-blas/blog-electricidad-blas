from blog.datos import estados_post
from blog.modelos import Autor, Post


def validar_post(post):
    """Valida una instancia de Post según las reglas del blog."""
    if not isinstance(post, Post):
        return False, "El post debe ser una instancia de Post."

    if post.id is None or not isinstance(post.id, int) or isinstance(post.id, bool):
        return False, "El 'id' debe ser un entero válido."

    if not isinstance(post.titulo, str) or not post.titulo.strip():
        return False, "El título no puede estar vacío."

    if not isinstance(post.contenido, str) or not post.contenido.strip():
        return False, "El contenido no puede estar vacío."

    if not isinstance(post.autor, Autor) or not post.autor.nombre.strip():
        return False, "El autor debe ser una instancia de Autor con nombre válido."

    if not isinstance(post.tags, list):
        return False, "El campo 'tags' debe ser una lista."

    if post.estado not in estados_post:
        return False, f"El estado '{post.estado}' no es válido. Opciones: {estados_post}"

    return True, "Post válido"


