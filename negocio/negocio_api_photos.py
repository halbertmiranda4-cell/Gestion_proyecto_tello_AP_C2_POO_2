import requests
from auxiliares import url_photos, tiempo_espera, procesar_respuesta


def obtener_fotos():
    """GET: consulta todos los registros. Retorna (exito, datos, mensaje)."""
    return procesar_respuesta(requests.get(url_photos, timeout=tiempo_espera))


def obtener_foto(id_registro: int):
    """GET por ID: consulta un solo registro."""
    return procesar_respuesta(requests.get(f'{url_photos}/{id_registro}', timeout=tiempo_espera))


def crear_foto(datos: dict):
    """POST: crea un registro de prueba."""
    return procesar_respuesta(requests.post(url_photos, json=datos, timeout=tiempo_espera))


def actualizar_foto(id_registro: int, datos: dict):
    """PUT: actualiza un registro de prueba."""
    return procesar_respuesta(requests.put(f'{url_photos}/{id_registro}', json=datos, timeout=tiempo_espera))


def eliminar_foto(id_registro: int):
    """DELETE: elimina un registro de prueba."""
    return procesar_respuesta(requests.delete(f'{url_photos}/{id_registro}', timeout=tiempo_espera)) 