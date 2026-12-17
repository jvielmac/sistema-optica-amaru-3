from django.core.management.base import BaseCommand, CommandError
from appAuth.models import Usuario
from appAuth.forms import FormRegistroCliente, FormRegistroGestion


def guardar_cliente(form, msg_exito: str):
    """Guarda el cliente en la BD o lanza CommandError con los errores
    de entrada."""

    if form.is_valid():
        form.save(commit=True)
        return msg_exito
    else:
        msg = 'Error al validar los datos:'
        raise CommandError(f"{msg}\n{form.errors.as_text()}")


class Command(BaseCommand):
    help = "Registra un Usuario en la aplicación."

    roles = {
        'ventas': Usuario.Rol.VENTAS,
        'tecnologo': Usuario.Rol.TECNOLOGO,
        'administrador': Usuario.Rol.ADMINISTRADOR,
        'admin_sistema': Usuario.Rol.ADMIN_SISTEMA,
    }

    def add_arguments(self, parser):
        parser.add_argument('email', type=str)
        parser.add_argument('password', type=str)
        parser.add_argument('nombres', type=str)
        parser.add_argument('apellidos', type=str)
        parser.add_argument('rut', type=str)

        parser.add_argument('--cliente', action='store_true', help='El usuario es un cliente')
        parser.add_argument('-t', type=str, help='Teléfono del cliente')
        parser.add_argument('--wapp', action='store_true', help='Avisos por Whatsapp')
        parser.add_argument('--correo', action='store_true', help='Avisos por correo')

        parser.add_argument('--gestion', type=str, help='Rol de gestión', choices=self.roles)


    def handle(self, *args, **options):
        self.check_migrations()
        email = options['email']
        password = options['password']
        nombres = options['nombres']
        apellidos = options['apellidos']
        rut = options['rut']

        if options.get('cliente'):
            telefono = options.get('t')
            if telefono is None:
                raise CommandError('Debes ingresar el telefono del cliente usando la opcion -t')

            cliente_form = FormRegistroCliente({
                'first_name': nombres,
                'last_name': apellidos,
                'email': email,
                'rut': rut,
                'telefono': telefono,
                'avisos_whatsapp': options.get('--wapp', False),
                'avisos_correo': options.get('--correo', False),
                'consentimiento_uso_datos': True,
                'password1': password,
                'password2': password,
            })

            self.stdout.write(
                guardar_cliente(cliente_form, 'Cliente creado con éxito.')
            )
        elif options.get('gestion'):
            rol = options['gestion']

            gestion_form = FormRegistroGestion({
                'rol': self.roles[rol],
                'first_name': nombres,
                'last_name': apellidos,
                'email': email,
                'rut': rut,
                'password1': password,
                'password2': password,
            })

            self.stdout.write(
                guardar_cliente(gestion_form, f"Usuario con rol {rol} creado con éxito.")
            )
        else:
            raise CommandError('Debes indicar el tipo de usuario con --cliente o --gestion <rol>')