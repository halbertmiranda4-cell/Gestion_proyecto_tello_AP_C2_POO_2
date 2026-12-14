tiempo_espera = 10   # segundos máximos de espera por cada solicitud


def es_exitosa(respuesta) -> bool:
    """Una respuesta es exitosa si su código HTTP está en el rango 2xx."""
    return 200 <= respuesta.status_code < 300


def procesar_respuesta(respuesta) -> tuple:
    """Convierte una respuesta de requests en una tupla (exito, datos, mensaje).
    - exito: True si el código es 2xx.
    - datos: el JSON de la respuesta (None si no venía JSON).
    - mensaje: el código HTTP con su descripción, ej: '200 OK' o '404 Not Found'."""
    try:
        datos = respuesta.json()
    except ValueError:
        datos = None
    mensaje = f'HTTP {respuesta.status_code} {respuesta.reason}'
    return es_exitosa(respuesta), datos, mensaje 