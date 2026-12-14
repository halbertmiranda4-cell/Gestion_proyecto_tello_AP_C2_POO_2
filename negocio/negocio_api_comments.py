import requests
from auxiliares import url_comments, tiempo_espera, procesar_respuesta


def obtener_comentarios():
    """GET: consulta todos los registros. Retorna (exito, datos, mensaje)."""
    return procesar_respuesta(requests.get(url_comments, timeout=tiempo_espera))


def obtener_comentario(id_registro: int):
    """GET por ID: consulta un solo registro."""
    return procesar_respuesta(requests.get(f'{url_comments}/{id_registro}', timeout=tiempo_espera))


def crear_comentario(datos: dict):
    """POST: crea un registro de prueba."""
    return procesar_respuesta(requests.post(url_comments, json=datos, timeout=tiempo_espera))


def actualizar_comentario(id_registro: int, datos: dict):
    """PUT: actualiza un registro de prueba."""
    return procesar_respuesta(requests.put(f'{url_comments}/{id_registro}', json=datos, timeout=tiempo_espera))


def eliminar_comentario(id_registro: int):
    """DELETE: elimina un registro de prueba."""
    return procesar_respuesta(requests.delete(f'{url_comments}/{id_registro}', timeout=tiempo_espera)) 