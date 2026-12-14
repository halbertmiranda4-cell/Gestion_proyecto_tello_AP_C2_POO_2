import requests
from auxiliares import url_albums, tiempo_espera, procesar_respuesta


def obtener_albumes():
    """GET: consulta todos los registros. Retorna (exito, datos, mensaje)."""
    return procesar_respuesta(requests.get(url_albums, timeout=tiempo_espera))


def obtener_album(id_registro: int):
    """GET por ID: consulta un solo registro."""
    return procesar_respuesta(requests.get(f'{url_albums}/{id_registro}', timeout=tiempo_espera))


def crear_album(datos: dict):
    """POST: crea un registro de prueba."""
    return procesar_respuesta(requests.post(url_albums, json=datos, timeout=tiempo_espera))


def actualizar_album(id_registro: int, datos: dict):
    """PUT: actualiza un registro de prueba."""
    return procesar_respuesta(requests.put(f'{url_albums}/{id_registro}', json=datos, timeout=tiempo_espera))


def eliminar_album(id_registro: int):
    """DELETE: elimina un registro de prueba."""
    return procesar_respuesta(requests.delete(f'{url_albums}/{id_registro}', timeout=tiempo_espera))