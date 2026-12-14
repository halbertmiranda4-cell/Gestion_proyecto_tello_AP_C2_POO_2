import requests
from auxiliares import url_users, tiempo_espera, procesar_respuesta


def obtener_usuarios():
    """GET: consulta todos los registros. Retorna (exito, datos, mensaje)."""
    return procesar_respuesta(requests.get(url_users, timeout=tiempo_espera))


def obtener_usuario(id_registro: int):
    """GET por ID: consulta un solo registro."""
    return procesar_respuesta(requests.get(f'{url_users}/{id_registro}', timeout=tiempo_espera))


def crear_usuario(datos: dict):
    """POST: crea un registro de prueba."""
    return procesar_respuesta(requests.post(url_users, json=datos, timeout=tiempo_espera))


def actualizar_usuario(id_registro: int, datos: dict):
    """PUT: actualiza un registro de prueba."""
    return procesar_respuesta(requests.put(f'{url_users}/{id_registro}', json=datos, timeout=tiempo_espera))


def eliminar_usuario(id_registro: int):
    """DELETE: elimina un registro de prueba."""
    return procesar_respuesta(requests.delete(f'{url_users}/{id_registro}', timeout=tiempo_espera)) 