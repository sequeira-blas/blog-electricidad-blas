import json
from pathlib import Path

RUTA_POSTS_JSON = Path("posts.json")

autor_predeterminado_data = {
    "nombre": "Blas Sequeira",
    "bio": "Electricista automotor",
    "especialidad": "Burros de arranque y Alternadores",
    "redes_sociales": ["@blas_seq", "@blas_94"],
}

estados_post = ("borrador", "publicado", "archivado")

etiquetas_blog = {"Burros de arranque", "Alternadores", "Bateria", "Lamparas"}

posts_iniciales_data = [
    {
        "id": 1,
        "titulo": "Primeros pasos con Burros de arranque",
        "contenido": "Desarme y partes de Burros de arranque",
        "autor": autor_predeterminado_data,
        "tags": ["Burros de arranque", "Principiantes"],
        "estado": "publicado",
    },
    {
        "id": 2,
        "titulo": "Qué es un Alternador",
        "contenido": "Desarme y partes de alternador",
        "autor": autor_predeterminado_data,
        "tags": ["Burros de arranque", "Alternadores", "Bateria"],
        "estado": "borrador",
    },
    {
        "id": 3,
        "titulo": "Organizando valores de carga Bateria",
        "contenido": "Revision de carga de bateria",
        "autor": autor_predeterminado_data,
        "tags": ["Burros de arranque", "Bateria"],
        "estado": "archivado",
    },
    {
        "id": 4,
        "titulo": "",
        "contenido": "Prueba de error en validación",
        "autor": "Blas Sequeira",
        "tags": [],
        "estado": "invalido",
    },
]


def guardar_posts_json(posts_dicts, ruta=RUTA_POSTS_JSON):
    """Guarda una lista de diccionarios de posts en un archivo JSON."""
    try:
        ruta_archivo = Path(ruta)
        with ruta_archivo.open("w", encoding="utf-8") as archivo:
            json.dump(posts_dicts, archivo, ensure_ascii=False, indent=2)
        return True, f"Datos guardados correctamente en '{ruta_archivo}'."
    except OSError as error:
        return False, f"Error de escritura al guardar '{ruta}': {error}"


def cargar_posts_json(ruta=RUTA_POSTS_JSON):
    """
    Carga la lista de diccionarios desde posts.json.
    Si el archivo no existe, está vacío o tiene JSON inválido, no falla.
    """
    ruta_archivo = Path(ruta)

    if not ruta_archivo.exists():
        guardar_posts_json(posts_iniciales_data, ruta_archivo)
        return [dict(item) for item in posts_iniciales_data]

    try:
        contenido = ruta_archivo.read_text(encoding="utf-8").strip()
        if not contenido:
            print(f"[AVISO] '{ruta_archivo}' está vacío. Se cargan los datos iniciales.")
            return [dict(item) for item in posts_iniciales_data]

        datos = json.loads(contenido)
        if not isinstance(datos, list):
            print(f"[AVISO] El contenido de '{ruta_archivo}' no es una lista. Se cargan los datos iniciales.")
            return [dict(item) for item in posts_iniciales_data]

        return datos
    except json.JSONDecodeError as error:
        print(f"[AVISO] JSON inválido en '{ruta_archivo}' ({error}). Se cargan los datos iniciales.")
        return [dict(item) for item in posts_iniciales_data]
    except OSError as error:
        print(f"[AVISO] No se pudo leer '{ruta_archivo}' ({error}). Se cargan los datos iniciales.")
        return [dict(item) for item in posts_iniciales_data]