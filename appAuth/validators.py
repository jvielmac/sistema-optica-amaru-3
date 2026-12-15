from django.core.exceptions import ValidationError
import re


def calcular_dv(cuerpo):
    suma = 0
    multiplo = 2
    for digito in reversed(cuerpo):
        suma += int(digito) * multiplo
        multiplo = 2 if multiplo == 7 else multiplo + 1
    resto = 11 - (suma % 11)
    return {11: '0', 10: 'K'}.get(resto, str(resto))

def rut_valido(valor):
    try:
        valor_numero, valor_dv = valor.split('-', 1)
    except:
        raise ValidationError('El formato del rut no es valido')

    if len(valor_numero) > 8:
        raise ValidationError('Número de RUT demasiado largo')

    if valor_dv != calcular_dv(valor_numero):
        raise ValidationError('Digito verificador inválido')

def telefono_valido(valor):
    if re.search(r'^\+56 9[0-9]{8}$', valor) is None:
        raise ValidationError('El formato del teléfono no es valido')