from typing import Any
from django import forms
from django.core.exceptions import ValidationError
from django.db import transaction
from django.contrib.auth.forms import AuthenticationForm

from appAuth import models, validators
from appHelpers.form_helpers import SubmitButton

class FormRegistroCliente(SubmitButton, forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = self._agregar_boton("Crear Cuenta", [
            'first_name',
            'last_name',
            'email',
            'rut',
            'telefono',
            'avisos_whatsapp',
            'avisos_correo',
            'consentimiento_uso_datos',
            'password1',
            'password2',
        ])

    # Campos del perfil de cliente
    telefono = forms.CharField(
        max_length=16,
        help_text='Formato +56 912345678',
        validators=[validators.telefono_valido],
        required=True
    )
    avisos_whatsapp = forms.BooleanField()
    avisos_correo = forms.BooleanField()
    consentimiento_uso_datos = forms.BooleanField(required=True)

    # Passwords
    password1 = forms.CharField(strip=False)
    password2 = forms.CharField(strip=False)

    class Meta:
        model = models.Usuario
        fields = ['first_name', 'last_name', 'email', 'rut']
        widgets = {
            'email': forms.widgets.EmailInput,
        }

    def clean(self) -> dict[str, Any]:
        cleaned = super().clean()
        if not cleaned['consentimiento_uso_datos']:
            raise ValidationError('Debes consentir el uso de datos')

        p1 = cleaned.get('password1')
        p2 = cleaned.get('password2')

        if p1 is None or p2 is None:
            raise ValidationError('Debes ingresar una contraseña')

        if p1 != p2:
            raise ValidationError('Las contraseñas no coinciden')

        return cleaned

    @transaction.atomic
    def save(self, commit: bool = True) -> Any:
        perfil = models.PerfilCliente(
            telefono = self.cleaned_data['telefono'],
            avisos_whatsapp = self.cleaned_data['avisos_whatsapp'],
            avisos_correo = self.cleaned_data['avisos_correo'],
            consentimiento_uso_datos = True,
        )
        usuario : models.Usuario = super().save(commit=False)

        usuario.username = usuario.email
        usuario.is_staff = False
        usuario.rol = models.Usuario.Rol.CLIENTE
        usuario.set_password(self.cleaned_data['password1'])
        usuario.perfil_cliente = perfil

        if commit:
            perfil.save()
            usuario.save()
            self.save_m2m()

        return self

class FormLogin(SubmitButton, AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = self._agregar_boton("Ingresar", [
            'username',
            'password',
        ])
