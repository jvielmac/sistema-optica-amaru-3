from django.contrib.auth.models import AbstractUser
from django.db import models, transaction

from appAuth import validators

class PerfilCliente(models.Model):
    telefono = models.CharField(
        'teléfono',
        max_length=16,
        help_text='Formato +56 912345678',
        validators=[validators.telefono_valido]
    )
    avisos_whatsapp = models.BooleanField('avisos por WhatsApp', default=True)
    avisos_correo = models.BooleanField('avisos por correo', default=True)
    consentimiento_uso_datos = models.BooleanField('consentimiento de uso de datos', default=False)


class Usuario(AbstractUser):
    """Adaptaciones de AbstractUser:

    username = AbstrctUser.email
    first_name = (Todos los nombres del usuario)
    last_name = (Ambos apellidos del usuario)
    email = (igual)
    is_staff = True para administradores y admins_sistema, False para los demás
    is_active = True
    """
    class Rol(models.TextChoices):
        CLIENTE = 'cliente', 'Cliente'
        VENTAS = 'ventas', 'Ventas'
        TECNOLOGO = 'tecnologo', 'Tecnólogo médico'
        ADMINISTRADOR = 'administrador', 'Administrador'
        ADMIN_SISTEMA = 'admin_sistema', 'Administrador de sistema'

    rut = models.CharField(
        'RUT',
        max_length=12,
        unique=True,
        help_text='Formato 12345678-5',
        validators=[validators.rut_valido]
    )

    rol = models.CharField(max_length=40, choices=Rol.choices)

    perfil_cliente = models.OneToOneField(
        PerfilCliente,
        null=True, blank=True,
        on_delete=models.CASCADE,
        related_name='perfil_cliente'
    )

    @property
    def es_gestion(self):
        return self.rol != self.Rol.CLIENTE

    @property
    def nombres(self):
        return self.first_name

    @property
    def apellidos(self):
        return self.last_name

    @property
    def nombre_apellido(self):
        nombre = self.first_name.split(maxsplit=1)[0]
        apellido = self.last_name.split(maxsplit=1)[0]
        return f'{nombre} {apellido}'

    @property
    def nombre(self):
        return self.first_name.split(maxsplit=1)[0]

    @property
    def apellido(self):
        return self.last_name.split(maxsplit=1)[0]