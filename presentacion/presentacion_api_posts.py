from auxiliares import pedir_texto, confirmar, operacion_cancelada
from negocio import obtener_posts, obtener_post, crear_post, actualizar_post, eliminar_post
from presentacion.presentacion_comun import pedir_id, mostrar_lista, mostrar_uno, mostrar_escritura

id_maximo = 100
usuario_maximo = 10


def mostrar_posts():
    mostrar_lista(obtener_posts(), ('ID', 'Usuario', 'Título', 'Contenido'),
                  lambda p: (p.get('id'), p.get('userId'), p.get('title'), p.get('body')))


def mostrar_post_por_id():
    id_post = pedir_id(f'Ingrese el ID de la publicación [1-{id_maximo}]: ', 1, id_maximo)
    mostrar_uno(obtener_post(id_post))


def pedir_datos_post() -> dict:
    return {
        'userId': pedir_id(f'ID del usuario [1-{usuario_maximo}]: ', 1, usuario_maximo),
        'title': pedir_texto('Título: '),
        'body': pedir_texto('Contenido: ')
    }


def solicitar_datos_post():
    mostrar_escritura(crear_post(pedir_datos_post()), 'Publicación creada')


def solicitar_modificacion_post():
    id_post = pedir_id(f'ID de la publicación a actualizar [1-{id_maximo}]: ', 1, id_maximo)
    datos = pedir_datos_post()
    datos['id'] = id_post
    mostrar_escritura(actualizar_post(id_post, datos), 'Publicación actualizada')


def solicitar_eliminar_post():
    id_post = pedir_id(f'ID de la publicación a eliminar [1-{id_maximo}]: ', 1, id_maximo)
    if confirmar(f'¿Eliminar la publicación {id_post}?'):
        mostrar_escritura(eliminar_post(id_post), f'Publicación {id_post} eliminada')
    else:
        print(operacion_cancelada) 