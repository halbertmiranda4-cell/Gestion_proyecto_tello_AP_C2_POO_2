from auxiliares import pedir_texto, confirmar, operacion_cancelada
from negocio import obtener_albumes, obtener_album, crear_album, actualizar_album, eliminar_album
from presentacion.presentacion_comun import pedir_id, mostrar_lista, mostrar_uno, mostrar_escritura

id_maximo = 100
usuario_maximo = 10


def mostrar_albumes():
    mostrar_lista(obtener_albumes(), ('ID', 'Usuario', 'Título'),
                  lambda a: (a.get('id'), a.get('userId'), a.get('title')))


def mostrar_album_por_id():
    id_album = pedir_id(f'Ingrese el ID del álbum [1-{id_maximo}]: ', 1, id_maximo)
    mostrar_uno(obtener_album(id_album))


def pedir_datos_album() -> dict:
    return {
        'userId': pedir_id(f'ID del usuario [1-{usuario_maximo}]: ', 1, usuario_maximo),
        'title': pedir_texto('Título del álbum: ')
    }


def solicitar_datos_album():
    mostrar_escritura(crear_album(pedir_datos_album()), 'Álbum creado')


def solicitar_modificacion_album():
    id_album = pedir_id(f'ID del álbum a actualizar [1-{id_maximo}]: ', 1, id_maximo)
    datos = pedir_datos_album()
    datos['id'] = id_album
    mostrar_escritura(actualizar_album(id_album, datos), 'Álbum actualizado')


def solicitar_eliminar_album():
    id_album = pedir_id(f'ID del álbum a eliminar [1-{id_maximo}]: ', 1, id_maximo)
    if confirmar(f'¿Eliminar el álbum {id_album}?'):
        mostrar_escritura(eliminar_album(id_album), f'Álbum {id_album} eliminado')
    else:
        print(operacion_cancelada) 