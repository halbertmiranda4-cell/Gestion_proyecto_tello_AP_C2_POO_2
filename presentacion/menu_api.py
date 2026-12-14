import requests
from auxiliares import (
    titulo_api, menu_grupos_api, menu_crud, opcion_invalida, menu_anterior, mensaje_error
)
from presentacion.presentacion_api_posts import (
    mostrar_posts, mostrar_post_por_id, solicitar_datos_post, solicitar_modificacion_post, solicitar_eliminar_post
)
from presentacion.presentacion_api_comments import (
    mostrar_comentarios, mostrar_comentario_por_id, solicitar_datos_comentario,
    solicitar_modificacion_comentario, solicitar_eliminar_comentario
)
from presentacion.presentacion_api_albums import (
    mostrar_albumes, mostrar_album_por_id, solicitar_datos_album, solicitar_modificacion_album, solicitar_eliminar_album
)
from presentacion.presentacion_api_photos import (
    mostrar_fotos, mostrar_foto_por_id, solicitar_datos_foto, solicitar_modificacion_foto, solicitar_eliminar_foto
)
from presentacion.presentacion_api_todos import (
    mostrar_tareas, mostrar_tarea_por_id, solicitar_datos_tarea, solicitar_modificacion_tarea, solicitar_eliminar_tarea
)
from presentacion.presentacion_api_users import (
    mostrar_usuarios, mostrar_usuario_por_id, solicitar_datos_usuario,
    solicitar_modificacion_usuario, solicitar_eliminar_usuario
)


def ejecutar_accion(accion):
    """Ejecuta una opción del menú. Si falla la conexión con la API, muestra el error y vuelve al menú."""
    try:
        accion()
    except requests.exceptions.Timeout:
        print(f'{mensaje_error}la API tardó demasiado en responder.\n')
    except requests.exceptions.ConnectionError:
        print(f'{mensaje_error}no se pudo conectar con la API. Revise su conexión a internet.\n')
    except requests.exceptions.RequestException as error:
        print(f'{mensaje_error}{error}\n')


def ejecutar_submenu(titulo: str, acciones: dict):
    """Submenú CRUD: es el mismo para todos los grupos, solo cambian el título y las acciones."""
    while True:
        print(f'\n--- {titulo} ---')
        for clave, texto in menu_crud.items():
            print(f'[{clave}] - {texto}')
        opcion = input(f'\nIngrese su opción [1-{len(menu_crud)}]: ').strip()
        if opcion == '6':
            print(menu_anterior)
            break
        accion = acciones.get(opcion)
        if accion:
            ejecutar_accion(accion)
        else:
            print(opcion_invalida)


def menu_posts():
    ejecutar_submenu('posts', {
        '1': mostrar_posts,
        '2': mostrar_post_por_id,
        '3': solicitar_datos_post,
        '4': solicitar_modificacion_post,
        '5': solicitar_eliminar_post
    })


def menu_comments():
    ejecutar_submenu('comments', {
        '1': mostrar_comentarios,
        '2': mostrar_comentario_por_id,
        '3': solicitar_datos_comentario,
        '4': solicitar_modificacion_comentario,
        '5': solicitar_eliminar_comentario
    })


def menu_albums():
    ejecutar_submenu('albums', {
        '1': mostrar_albumes,
        '2': mostrar_album_por_id,
        '3': solicitar_datos_album,
        '4': solicitar_modificacion_album,
        '5': solicitar_eliminar_album
    })


def menu_photos():
    ejecutar_submenu('photos', {
        '1': mostrar_fotos,
        '2': mostrar_foto_por_id,
        '3': solicitar_datos_foto,
        '4': solicitar_modificacion_foto,
        '5': solicitar_eliminar_foto
    })


def menu_todos():
    ejecutar_submenu('todos', {
        '1': mostrar_tareas,
        '2': mostrar_tarea_por_id,
        '3': solicitar_datos_tarea,
        '4': solicitar_modificacion_tarea,
        '5': solicitar_eliminar_tarea
    })


def menu_users():
    ejecutar_submenu('users', {
        '1': mostrar_usuarios,
        '2': mostrar_usuario_por_id,
        '3': solicitar_datos_usuario,
        '4': solicitar_modificacion_usuario,
        '5': solicitar_eliminar_usuario
    })


def menu_principal():
    grupos = {
        '1': menu_posts,
        '2': menu_comments,
        '3': menu_albums,
        '4': menu_photos,
        '5': menu_todos,
        '6': menu_users
    }
    print(f'\n{titulo_api}')
    print('=' * len(titulo_api))
    while True:
        print('\n--- Menú principal ---')
        for clave, texto in menu_grupos_api.items():
            print(f'[{clave}] - {texto}')
        opcion = input('\nIngrese su opción [0-6]: ').strip()
        if opcion == '0':
            print('Saliendo...')
            break
        submenu = grupos.get(opcion)
        if submenu:
            submenu()
        else:
            print(opcion_invalida) 