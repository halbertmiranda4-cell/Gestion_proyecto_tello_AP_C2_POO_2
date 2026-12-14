from auxiliares import pedir_texto, confirmar, operacion_cancelada
from negocio import obtener_fotos, obtener_foto, crear_foto, actualizar_foto, eliminar_foto
from presentacion.presentacion_comun import pedir_id, pedir_url, mostrar_lista, mostrar_uno, mostrar_escritura

id_maximo = 5000
album_maximo = 100
limite_tabla = 100   # la API tiene 5000 fotos: se muestran solo las primeras en pantalla


def mostrar_fotos():
    mostrar_lista(obtener_fotos(), ('ID', 'Álbum', 'Título', 'URL', 'Miniatura'),
                  lambda f: (f.get('id'), f.get('albumId'), f.get('title'), f.get('url'), f.get('thumbnailUrl')),
                  limite_tabla)


def mostrar_foto_por_id():
    id_foto = pedir_id(f'Ingrese el ID de la foto [1-{id_maximo}]: ', 1, id_maximo)
    mostrar_uno(obtener_foto(id_foto))


def pedir_datos_foto() -> dict:
    return {
        'albumId': pedir_id(f'ID del álbum [1-{album_maximo}]: ', 1, album_maximo),
        'title': pedir_texto('Título de la foto: '),
        'url': pedir_url('URL de la foto: '),
        'thumbnailUrl': pedir_url('URL de la miniatura: ')
    }


def solicitar_datos_foto():
    mostrar_escritura(crear_foto(pedir_datos_foto()), 'Foto creada')


def solicitar_modificacion_foto():
    id_foto = pedir_id(f'ID de la foto a actualizar [1-{id_maximo}]: ', 1, id_maximo)
    datos = pedir_datos_foto()
    datos['id'] = id_foto
    mostrar_escritura(actualizar_foto(id_foto, datos), 'Foto actualizada')


def solicitar_eliminar_foto():
    id_foto = pedir_id(f'ID de la foto a eliminar [1-{id_maximo}]: ', 1, id_maximo)
    if confirmar(f'¿Eliminar la foto {id_foto}?'):
        mostrar_escritura(eliminar_foto(id_foto), f'Foto {id_foto} eliminada')
    else:
        print(operacion_cancelada) 