from auxiliares import pedir_texto, confirmar, operacion_cancelada
from negocio import obtener_usuarios, obtener_usuario, crear_usuario, actualizar_usuario, eliminar_usuario
from presentacion.presentacion_comun import (
    pedir_id, pedir_correo, mostrar_lista, mostrar_uno, mostrar_escritura
)

id_maximo = 10


def mostrar_usuarios():
    mostrar_lista(obtener_usuarios(), ('ID', 'Nombre', 'Usuario', 'Correo', 'Teléfono', 'Sitio web', 'Empresa', 'Ciudad'),
                  lambda u: (u.get('id'), u.get('name'), u.get('username'), u.get('email'), u.get('phone'),
                             u.get('website'), u.get('company', {}).get('name'), u.get('address', {}).get('city')))


def mostrar_usuario_por_id():
    id_usuario = pedir_id(f'Ingrese el ID del usuario [1-{id_maximo}]: ', 1, id_maximo)
    mostrar_uno(obtener_usuario(id_usuario))


def pedir_datos_usuario() -> dict:
    """address y company son objetos anidados: se piden por separado y se arma el diccionario."""
    datos = {
        'name': pedir_texto('Nombre completo: '),
        'username': pedir_texto('Nombre de usuario: '),
        'email': pedir_correo('Correo: ')
    }
    print('-- Dirección --')
    datos['address'] = {
        'street': pedir_texto('Calle: '),
        'suite': pedir_texto('Departamento/Suite: '),
        'city': pedir_texto('Ciudad: '),
        'zipcode': pedir_texto('Código postal: ')
    }
    datos['phone'] = pedir_texto('Teléfono: ')
    datos['website'] = pedir_texto('Sitio web: ')
    print('-- Empresa --')
    datos['company'] = {
        'name': pedir_texto('Nombre de la empresa: '),
        'catchPhrase': pedir_texto('Frase de la empresa: '),
        'bs': pedir_texto('Rubro (bs): ')
    }
    return datos


def solicitar_datos_usuario():
    mostrar_escritura(crear_usuario(pedir_datos_usuario()), 'Usuario creado')


def solicitar_modificacion_usuario():
    id_usuario = pedir_id(f'ID del usuario a actualizar [1-{id_maximo}]: ', 1, id_maximo)
    datos = pedir_datos_usuario()
    datos['id'] = id_usuario
    mostrar_escritura(actualizar_usuario(id_usuario, datos), 'Usuario actualizado')


def solicitar_eliminar_usuario():
    id_usuario = pedir_id(f'ID del usuario a eliminar [1-{id_maximo}]: ', 1, id_maximo)
    if confirmar(f'¿Eliminar el usuario {id_usuario}?'):
        mostrar_escritura(eliminar_usuario(id_usuario), f'Usuario {id_usuario} eliminado')
    else:
        print(operacion_cancelada) 