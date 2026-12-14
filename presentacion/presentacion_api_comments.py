from auxiliares import pedir_texto, confirmar, operacion_cancelada
from negocio import (
    obtener_comentarios, obtener_comentario, crear_comentario, actualizar_comentario, eliminar_comentario
)
from presentacion.presentacion_comun import (
    pedir_id, pedir_correo, mostrar_lista, mostrar_uno, mostrar_escritura
)

id_maximo = 500
post_maximo = 100


def mostrar_comentarios():
    mostrar_lista(obtener_comentarios(), ('ID', 'Post', 'Nombre', 'Correo', 'Contenido'),
                  lambda c: (c.get('id'), c.get('postId'), c.get('name'), c.get('email'), c.get('body')))


def mostrar_comentario_por_id():
    id_comentario = pedir_id(f'Ingrese el ID del comentario [1-{id_maximo}]: ', 1, id_maximo)
    mostrar_uno(obtener_comentario(id_comentario))


def pedir_datos_comentario() -> dict:
    return {
        'postId': pedir_id(f'ID de la publicación [1-{post_maximo}]: ', 1, post_maximo),
        'name': pedir_texto('Nombre (título del comentario): '),
        'email': pedir_correo('Correo: '),
        'body': pedir_texto('Contenido: ')
    }


def solicitar_datos_comentario():
    mostrar_escritura(crear_comentario(pedir_datos_comentario()), 'Comentario creado')


def solicitar_modificacion_comentario():
    id_comentario = pedir_id(f'ID del comentario a actualizar [1-{id_maximo}]: ', 1, id_maximo)
    datos = pedir_datos_comentario()
    datos['id'] = id_comentario
    mostrar_escritura(actualizar_comentario(id_comentario, datos), 'Comentario actualizado')


def solicitar_eliminar_comentario():
    id_comentario = pedir_id(f'ID del comentario a eliminar [1-{id_maximo}]: ', 1, id_maximo)
    if confirmar(f'¿Eliminar el comentario {id_comentario}?'):
        mostrar_escritura(eliminar_comentario(id_comentario), f'Comentario {id_comentario} eliminado')
    else:
        print(operacion_cancelada) 