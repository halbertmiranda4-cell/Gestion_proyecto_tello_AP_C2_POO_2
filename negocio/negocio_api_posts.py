import requests
from auxiliares import url_posts, tiempo_espera, procesar_respuesta


def obtener_posts():
    """GET: consulta todos los registros. Retorna (exito, datos, mensaje)."""
    return procesar_respuesta(requests.get(url_posts, timeout=tiempo_espera))


def obtener_post(id_registro: int):
    """GET por ID: consulta un solo registro."""
    return procesar_respuesta(requests.get(f'{url_posts}/{id_registro}', timeout=tiempo_espera))


def crear_post(datos: dict):
    """POST: crea un registro de prueba."""
    return procesar_respuesta(requests.post(url_posts, json=datos, timeout=tiempo_espera))


def actualizar_post(id_registro: int, datos: dict):
    """PUT: actualiza un registro de prueba."""
    return procesar_respuesta(requests.put(f'{url_posts}/{id_registro}', json=datos, timeout=tiempo_espera))


def eliminar_post(id_registro: int):
    """DELETE: elimina un registro de prueba."""
    return procesar_respuesta(requests.delete(f'{url_posts}/{id_registro}', timeout=tiempo_espera))