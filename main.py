<<<<<<< HEAD
from blog.datos import cargar_posts_json, guardar_posts_json
from blog.menu import (
    mostrar_menu,
    solicitar_datos_nuevo_post,
    solicitar_tag_busqueda,
    solicitar_termino_busqueda,
)
from blog.modelos import Blog


def ejecutar_programa():
    """Coordina el ciclo principal del blog desde consola."""
    datos_cargados = cargar_posts_json()
    blog = Blog.from_dict_list(datos_cargados)

    while True:
        try:
            opcion = mostrar_menu()

            if opcion == "1":
                blog.listar_posts()
            elif opcion == "2":
                termino = solicitar_termino_busqueda()
                blog.buscar_por_titulo(termino)
            elif opcion == "3":
                tag = solicitar_tag_busqueda()
                blog.filtrar_por_tag(tag)
            elif opcion == "4":
                datos_post = solicitar_datos_nuevo_post()
                creado, mensaje, _ = blog.crear_post(
                    titulo=datos_post["titulo"],
                    contenido=datos_post["contenido"],
                    autor=datos_post["autor"],
                    tags=datos_post["tags"],
                    estado=datos_post["estado"],
                )
                print(mensaje)
                if creado:
                    ok_save, msg_save = guardar_posts_json(blog.to_dict_list())
                    print(msg_save if ok_save else f"[ERROR] {msg_save}")
            elif opcion == "5":
                blog.validar_todos()
            elif opcion == "6":
                ok_save, msg_save = guardar_posts_json(blog.to_dict_list())
                print(msg_save)
            elif opcion == "7":
                ok_save, msg_save = guardar_posts_json(blog.to_dict_list())
                print(msg_save)
                print("¡Hasta pronto!")
                break
            else:
                print("Opción inválida. Elegí una opción del 1 al 7.")

        except Exception as error:
            print(f"\n[ERROR INESPERADO]: {error}")


if __name__ == "__main__":
=======
from blog.datos import cargar_posts_json, guardar_posts_json
from blog.menu import (
    mostrar_menu,
    solicitar_datos_nuevo_post,
    solicitar_tag_busqueda,
    solicitar_termino_busqueda,
)
from blog.modelos import Blog


def ejecutar_programa():
    """Coordina el ciclo principal del blog desde consola."""
    datos_cargados = cargar_posts_json()
    blog = Blog.from_dict_list(datos_cargados)

    while True:
        try:
            opcion = mostrar_menu()

            if opcion == "1":
                blog.listar_posts()
            elif opcion == "2":
                termino = solicitar_termino_busqueda()
                blog.buscar_por_titulo(termino)
            elif opcion == "3":
                tag = solicitar_tag_busqueda()
                blog.filtrar_por_tag(tag)
            elif opcion == "4":
                datos_post = solicitar_datos_nuevo_post()
                creado, mensaje, _ = blog.crear_post(
                    titulo=datos_post["titulo"],
                    contenido=datos_post["contenido"],
                    autor=datos_post["autor"],
                    tags=datos_post["tags"],
                    estado=datos_post["estado"],
                )
                print(mensaje)
                if creado:
                    ok_save, msg_save = guardar_posts_json(blog.to_dict_list())
                    print(msg_save if ok_save else f"[ERROR] {msg_save}")
            elif opcion == "5":
                blog.validar_todos()
            elif opcion == "6":
                ok_save, msg_save = guardar_posts_json(blog.to_dict_list())
                print(msg_save)
            elif opcion == "7":
                ok_save, msg_save = guardar_posts_json(blog.to_dict_list())
                print(msg_save)
                print("¡Hasta pronto!")
                break
            else:
                print("Opción inválida. Elegí una opción del 1 al 7.")

        except Exception as error:
            print(f"\n[ERROR INESPERADO]: {error}")


if __name__ == "__main__":
>>>>>>> d2a9facd8663d97359b62c56189c800edca368b7
    ejecutar_programa()