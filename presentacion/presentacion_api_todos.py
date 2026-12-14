from auxiliares import pedir_texto, confirmar, operacion_cancelada
from negocio import obtener_tareas, obtener_tarea, crear_tarea, actualizar_tarea, eliminar_tarea
from presentacion.presentacion_comun import pedir_id, mostrar_lista, mostrar_uno, mostrar_escritura

id_maximo = 200
usuario_maximo = 10


def mostrar_tareas():
    mostrar_lista(obtener_tareas(), ('ID', 'Usuario', 'Título', 'Completada'),
                  lambda t: (t.get('id'), t.get('userId'), t.get('title'), t.get('completed')))


def mostrar_tarea_por_id():
    id_tarea = pedir_id(f'Ingrese el ID de la tarea [1-{id_maximo}]: ', 1, id_maximo)
    mostrar_uno(obtener_tarea(id_tarea))


def pedir_datos_tarea() -> dict:
    return {
        'userId': pedir_id(f'ID del usuario [1-{usuario_maximo}]: ', 1, usuario_maximo),
        'title': pedir_texto('Título de la tarea: '),
        'completed': confirmar('¿La tarea está completada?')   # True / False (booleano)
    }


def solicitar_datos_tarea():
    mostrar_escritura(crear_tarea(pedir_datos_tarea()), 'Tarea creada')


def solicitar_modificacion_tarea():
    id_tarea = pedir_id(f'ID de la tarea a actualizar [1-{id_maximo}]: ', 1, id_maximo)
    datos = pedir_datos_tarea()
    datos['id'] = id_tarea
    mostrar_escritura(actualizar_tarea(id_tarea, datos), 'Tarea actualizada')


def solicitar_eliminar_tarea():
    id_tarea = pedir_id(f'ID de la tarea a eliminar [1-{id_maximo}]: ', 1, id_maximo)
    if confirmar(f'¿Eliminar la tarea {id_tarea}?'):
        mostrar_escritura(eliminar_tarea(id_tarea), f'Tarea {id_tarea} eliminada')
    else:
        print(operacion_cancelada) 