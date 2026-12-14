import requests
from auxiliares import url_todos, tiempo_espera, procesar_respuesta


def obtener_tareas():
    """GET: consulta todos los registros. Retorna (exito, datos, mensaje)."""
    return procesar_respuesta(requests.get(url_todos, timeout=tiempo_espera))


def obtener_tarea(id_registro: int):
    """GET por ID: consulta un solo registro."""
    return procesar_respuesta(requests.get(f'{url_todos}/{id_registro}', timeout=tiempo_espera))


def crear_tarea(datos: dict):
    """POST: crea un registro de prueba."""
    return procesar_respuesta(requests.post(url_todos, json=datos, timeout=tiempo_espera))


def actualizar_tarea(id_registro: int, datos: dict):
    """PUT: actualiza un registro de prueba."""
    return procesar_respuesta(requests.put(f'{url_todos}/{id_registro}', json=datos, timeout=tiempo_espera))


def eliminar_tarea(id_registro: int):
    """DELETE: elimina un registro de prueba."""
    return procesar_respuesta(requests.delete(f'{url_todos}/{id_registro}', timeout=tiempo_espera)) 