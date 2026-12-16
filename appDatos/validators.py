from django.core.exceptions import ValidationError

from appAuth.models import Usuario


def usuario_gestion(usuario):
    es_usuario = isinstance(usuario, Usuario)

    if not es_usuario:
        raise ValidationError('No es un usuario')

    if not usuario.es_gestion:
        raise ValidationError('El usuario no pertenece a gestion')


def usuario_cliente(usuario):
    es_usuario = isinstance(usuario, Usuario)

    if not es_usuario:
        raise ValidationError('No es un usuario')

    if usuario.rol != Usuario.Rol.CLIENTE:
        raise ValidationError('El usuario no es un cliente')


def usuario_con_rol(*roles):

    def validar_usuario(usuario):
        es_usuario = usuario and isinstance(usuario, Usuario)

        if not es_usuario:
            raise ValidationError('No es un usuario')

        if usuario.rol not in roles:
            raise ValidationError('El usuario no tiene el rol correcto')

    return validar_usuario


def numero_no_negativo(valor):
    if valor < 0:
        raise ValidationError('No se aceptan números negativos')