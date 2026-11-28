from blog.datos import estados_post


class Autor:
    """Representa a la persona autora del blog."""

    def __init__(
        self,
        nombre,
        bio="",
        especialidad="",
        redes_sociales=None,
    ):
        self.nombre = nombre
        self.bio = bio
        self.especialidad = especialidad
        self.redes_sociales = list(redes_sociales) if redes_sociales else []

    def to_dict(self):
        """Convierte la instancia de Autor en un diccionario serializable a JSON."""
        return {
            "nombre": self.nombre,
            "bio": self.bio,
            "especialidad": self.especialidad,
            "redes_sociales": list(self.redes_sociales),
        }

    @classmethod
    def from_dict(cls, data):
        """Reconstruye un objeto Autor a partir de un diccionario."""
        if not isinstance(data, dict):
            return cls(nombre="")
        return cls(
            nombre=data.get("nombre", ""),
            bio=data.get("bio", ""),
            especialidad=data.get("especialidad", ""),
            redes_sociales=data.get("redes_sociales", []),
        )

    def __str__(self):
        return self.nombre or "Autor desconocido"


class Post:
    """Representa una publicación del blog relacionada con un objeto Autor."""

    def __init__(
        self,
        id_post,
        titulo,
        contenido,
        autor,
        tags=None,
        estado="borrador",
    ):
        self.id = id_post
        self.titulo = titulo
        self.contenido = contenido
        self.autor = autor
        self.tags = list(tags) if isinstance(tags, list) else tags
        self.estado = estado

    def to_dict(self):
        """Convierte el Post (y su Autor) en un diccionario compatible con JSON."""
        if isinstance(self.autor, Autor):
            autor_serializado = self.autor.to_dict()
        elif isinstance(self.autor, dict):
            autor_serializado = self.autor
        else:
            autor_serializado = self.autor

        return {
            "id": self.id,
            "titulo": self.titulo,
            "contenido": self.contenido,
            "autor": autor_serializado,
            "tags": list(self.tags) if isinstance(self.tags, list) else self.tags,
            "estado": self.estado,
        }

    @classmethod
    def from_dict(cls, data):
        """Reconstruye un objeto Post a partir de un diccionario."""
        if not isinstance(data, dict):
            return cls(
                id_post=None,
                titulo="",
                contenido="",
                autor=None,
                tags=[],
                estado="invalido",
            )

        autor_raw = data.get("autor")
        if isinstance(autor_raw, dict):
            autor_obj = Autor.from_dict(autor_raw)
        else:
            # Se conserva el valor tal cual (ej. string inválido) para que validar_post lo detecte
            autor_obj = autor_raw

        return cls(
            id_post=data.get("id"),
            titulo=data.get("titulo", ""),
            contenido=data.get("contenido", ""),
            autor=autor_obj,
            tags=data.get("tags", []),
            estado=data.get("estado", ""),
        )


class Blog:
    """Centraliza la colección de objetos Post y las operaciones principales."""

    def __init__(self, posts=None):
        self.posts = list(posts) if posts else []

    def obtener_todos(self):
        """Retorna la lista completa de objetos Post cargados."""
        return self.posts

    def siguiente_id(self):
        """Calcula el próximo ID entero disponible para un post nuevo."""
        ids_validos = [
            p.id for p in self.posts
            if isinstance(p.id, int) and not isinstance(p.id, bool)
        ]
        return max(ids_validos, default=0) + 1

    def validar_post(self, post):
        """Valida las reglas de negocio de un objeto Post."""
        if not isinstance(post, Post):
            return False, "El elemento no es una instancia válida de Post."

        if post.id is None or not isinstance(post.id, int) or isinstance(post.id, bool):
            return False, "El 'id' debe ser un número entero válido."

        if not isinstance(post.titulo, str) or not post.titulo.strip():
            return False, "El título no puede estar vacío."

        if not isinstance(post.contenido, str) or not post.contenido.strip():
            return False, "El contenido no puede estar vacío."

        if not isinstance(post.autor, Autor) or not isinstance(post.autor.nombre, str) or not post.autor.nombre.strip():
            return False, "El autor debe ser una instancia de Autor con 'nombre' no vacío."

        if not isinstance(post.tags, list):
            return False, "El campo 'tags' debe ser una lista."

        if post.estado not in estados_post:
            return False, f"El estado '{post.estado}' no es válido. Opciones: {estados_post}"

        return True, "Post válido"

    def crear_post(self, titulo, contenido, autor, tags, estado="borrador"):
        """Crea un Post, lo valida y lo agrega a la lista del blog si es válido."""
        nuevo_post = Post(
            id_post=self.siguiente_id(),
            titulo=titulo,
            contenido=contenido,
            autor=autor,
            tags=tags,
            estado=estado,
        )
        es_valido, mensaje = self.validar_post(nuevo_post)
        if not es_valido:
            return False, mensaje, None

        self.posts.append(nuevo_post)
        return True, "Post creado y agregado correctamente.", nuevo_post

    def listar_posts(self):
        """Muestra todos los posts válidos e informa advertencias sobre los inválidos."""
        print("\n===== TODOS LOS POSTS =====")
        encontrados = 0

        for post in self.posts:
            es_valido, mensaje = self.validar_post(post)
            if es_valido:
                encontrados += 1
                print(f"ID: {post.id}")
                print(f"Título: {post.titulo}")
                print(f"Contenido: {post.contenido}")
                print(f"Autor: {post.autor.nombre}")
                print(f"Estado: {post.estado}")
                print(f"Tags: {', '.join(post.tags)}")
                print("-------------------------")
            else:
                post_id = post.id if isinstance(post, Post) else "Desconocido"
                print(f"[ADVERTENCIA] Post ID {post_id} omitido por error: {mensaje}")

        if encontrados == 0:
            print("No hay posts válidos para mostrar.")

    def buscar_por_titulo(self, termino):
        """Busca posts válidos cuyo título contenga el término indicado."""
        termino_limpio = termino.strip().lower()
        print(f"\n===== BUSCAR POR TÍTULO: '{termino_limpio}' =====")

        if not termino_limpio:
            print("Debe ingresar un término de búsqueda no vacío.")
            return []

        resultados = [
            post for post in self.posts
            if self.validar_post(post)[0] and termino_limpio in post.titulo.strip().lower()
        ]

        if resultados:
            for post in resultados:
                print(f"ID: {post.id} | Título: {post.titulo}")
                print(f"Autor: {post.autor.nombre} | Estado: {post.estado}")
                print("-------------------------")
        else:
            print("No se encontraron posts válidos con ese título.")

        return resultados

    def filtrar_por_tag(self, tag):
        """Filtra posts válidos que contengan la etiqueta solicitada."""
        tag_limpio = tag.strip().lower()
        print(f"\n===== FILTRAR POR TAG: '{tag_limpio}' =====")

        if not tag_limpio:
            print("Debe ingresar una etiqueta no vacía.")
            return []

        resultados = []
        for post in self.posts:
            es_valido, _ = self.validar_post(post)
            if es_valido:
                tags_minusculas = [t.strip().lower() for t in post.tags]
                if tag_limpio in tags_minusculas:
                    resultados.append(post)

        if resultados:
            for post in resultados:
                print(f"ID: {post.id} | Título: {post.titulo}")
                print(f"Autor: {post.autor.nombre}")
                print(f"Tags: {', '.join(post.tags)}")
                print("-------------------------")
        else:
            print("No se encontraron posts válidos con esa etiqueta.")

        return resultados

    def validar_todos(self):
        """Audita todos los posts cargados y muestra su estado de validez."""
        print("\n===== AUDITORÍA DE POSTS =====")
        for i, post in enumerate(self.posts):
            es_valido, mensaje = self.validar_post(post)
            post_id = post.id if isinstance(post, Post) else "N/A"
            estado_str = "VÁLIDO" if es_valido else f"INVÁLIDO -> {mensaje}"
            print(f"Índice {i} (ID: {post_id}): {estado_str}")

    def to_dict_list(self):
        """Convierte toda la lista de objetos Post a una lista de diccionarios."""
        return [
            post.to_dict() if isinstance(post, Post) else post
            for post in self.posts
        ]

    @classmethod
    def from_dict_list(cls, data_list):
        """Reconstruye una instancia de Blog desde una lista de diccionarios."""
        if not isinstance(data_list, list):
            return cls([])
        objetos_post = [Post.from_dict(item) for item in data_list]
        return cls(objetos_post)