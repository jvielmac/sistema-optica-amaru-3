from django.test import TestCase
from django.urls import reverse

from .models import Usuario


class RegistroClienteTests(TestCase):
    def test_post_creates_user_and_redirects_to_client_home(self):
        response = self.client.post(reverse('registro_clientes'), {
            'first_name': 'Ana',
            'last_name': 'Perez',
            'email': 'ana.perez@example.com',
            'rut': '12345678-5',
            'telefono': '+56 912345678',
            'avisos_whatsapp': 'on',
            'avisos_correo': 'on',
            'consentimiento_uso_datos': 'on',
            'password1': 'Cl4veSegura!2026',
            'password2': 'Cl4veSegura!2026',
        })

        self.assertRedirects(
            response,
            '/clientes/home',
            fetch_redirect_response=False,
        )
        usuario = Usuario.objects.get(email='ana.perez@example.com')
        self.assertTrue(usuario.check_password('Cl4veSegura!2026'))
        self.assertIsNotNone(usuario.perfil_cliente_id)
