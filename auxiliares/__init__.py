from auxiliares.mensajes import opcion_invalida, menu_anterior, mensaje_error, operacion_cancelada
from auxiliares.validaciones import validar_rut, validar_correo
from auxiliares.entradas import pedir_texto, pedir_entero, confirmar
from auxiliares.urls import url_posts, url_comments, url_albums, url_photos, url_todos, url_users
from auxiliares.menus import titulo_api, menu_grupos_api, menu_crud
from auxiliares.http_api import tiempo_espera, es_exitosa, procesar_respuesta 