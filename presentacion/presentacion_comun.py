from prettytable import PrettyTable
from auxiliares import (
    pedir_texto, pedir_entero, confirmar, validar_rut, validar_correo, operacion_cancelada
)


def mostrar_resultado(exito: bool, mensaje: str):
    print(('ERROR: ', 'OK: ')[exito] + mensaje + '\n')


def pedir_rut(mensaje: str) -> str:
    while True:
        rut = pedir_texto(mensaje)
        if validar_rut(rut):
            return rut
        print('RUT inválido. Intente nuevamente.')


def formatear_fecha(fecha) -> str:
    return fecha.strftime('%d-%m-%Y') if fecha else '-'


def solicitar_eliminacion(servicio, id_registro: int, pregunta: str):
    """Polimorfismo: recibe CUALQUIER servicio (usuarios, proyectos, listas, tarjetas...)
    y llama a su eliminar(). Esta función no sabe ni le importa cuál es:
    cada clase responde a eliminar() con su propia regla."""
    if confirmar(pregunta):
        mostrar_resultado(*servicio.eliminar(id_registro))
    else:
        print(operacion_cancelada)


# ---------------------------------------------------------------------------
# Entradas del usuario (API JSONPlaceholder)
# ---------------------------------------------------------------------------
def pedir_id(mensaje: str, minimo: int, maximo: int) -> int:
    """Pide un ID y lo repite hasta que esté entre minimo y maximo (ambos incluidos)."""
    while True:
        valor = pedir_entero(mensaje)
        if minimo <= valor <= maximo:
            return valor
        print(f'El ID debe estar entre {minimo} y {maximo}.')


def pedir_correo(mensaje: str) -> str:
    while True:
        correo = pedir_texto(mensaje)
        if validar_correo(correo):
            return correo
        print('Correo inválido. Ej: nombre@dominio.com')


def pedir_url(mensaje: str) -> str:
    while True:
        url = pedir_texto(mensaje)
        if url.lower().startswith(('http://', 'https://')):
            return url
        print('La URL debe comenzar con http:// o https://')


# ---------------------------------------------------------------------------
# Presentación de resultados
# ---------------------------------------------------------------------------
def formatear_valor(valor) -> str:
    if isinstance(valor, bool):
        return 'Sí' if valor else 'No'
    return str(valor)


def recortar(texto, largo: int = 40) -> str:
    texto = formatear_valor(texto).replace('\n', ' ')
    return texto if len(texto) <= largo else texto[:largo - 3] + '...'


def mostrar_tabla(columnas: tuple, filas: list, limite: int = None):
    """Muestra las filas en una tabla. Si se indica un límite, solo muestra esa cantidad."""
    tabla = PrettyTable()
    tabla.field_names = columnas
    tabla.align = 'l'
    for fila in filas[:limite]:
        tabla.add_row([recortar(valor) for valor in fila])
    print(tabla)
    if limite and len(filas) > limite:
        print(f'Mostrando {limite} de {len(filas)} registros.')


def mostrar_detalle(datos: dict, sangria: int = 0):
    """Muestra un registro campo por campo. Los objetos anidados (address, company) se muestran indentados."""
    for clave, valor in datos.items():
        if isinstance(valor, dict):
            print(f'{" " * sangria}{clave}:')
            mostrar_detalle(valor, sangria + 2)
        else:
            print(f'{" " * sangria}{clave}: {formatear_valor(valor)}')


def mostrar_lista(resultado: tuple, columnas: tuple, obtener_fila, limite: int = None):
    """GET de todos los registros. resultado = (exito, datos, mensaje) que viene de la capa de negocio.
    obtener_fila: función que recibe un registro (dict) y retorna la lista de valores de la fila."""
    exito, datos, mensaje = resultado
    if not exito:
        mostrar_resultado(False, mensaje)
        return
    if not datos:
        print('No hay registros para mostrar.\n')
        return
    mostrar_tabla(columnas, [obtener_fila(registro) for registro in datos], limite)
    mostrar_resultado(True, f'{len(datos)} registros obtenidos. ({mensaje})')


def mostrar_uno(resultado: tuple):
    """GET por ID: muestra el registro completo."""
    exito, datos, mensaje = resultado
    if exito and datos:
        mostrar_detalle(datos)
    mostrar_resultado(exito and bool(datos), mensaje if exito and datos else f'No se encontró el registro. ({mensaje})')


def mostrar_escritura(resultado: tuple, descripcion: str):
    """POST, PUT y DELETE: muestra la respuesta de la API (si trae datos) y el resultado."""
    exito, datos, mensaje = resultado
    if not exito:
        mostrar_resultado(False, mensaje)
        return
    if datos:
        mostrar_detalle(datos)
    mostrar_resultado(True, f'{descripcion}. ({mensaje}) JSONPlaceholder simula el cambio: no queda guardado.') 