def listar_posts_blog(blog):
    blog.listar_posts()


def buscar_posts_por_titulo(blog, termino):
    return blog.buscar_por_titulo(termino)


def filtrar_posts_por_tag(blog, tag):
    return blog.filtrar_por_tag(tag)


def auditar_posts_blog(blog):
    blog.validar_todos()