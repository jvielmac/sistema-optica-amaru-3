from typing import Any
from django import forms
from django.core.exceptions import ValidationError
from django.db import transaction
from django.contrib.auth.forms import AuthenticationForm
from crispy_forms.layout import Layout
from crispy_forms.helper import FormHelper

from appAuth import models, validators
from appHelpers.form.layout import BtnSubmit


MENSAJE_LEY_DATOS = """
Acepto el tratamiento de mis datos personales y de salud
(recetas) por parte de Óptica Amaru, segun la Ley 21.719.
"""

class FormRegistroCliente(forms.ModelForm):
    FORM_LAYOUT = Layout(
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
        BtnSubmit(value="Crear Cuenta")
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.layout = self.FORM_LAYOUT

    # Campos del perfil de cliente
    telefono = forms.CharField(
        max_length=16,
        help_text='Formato +56 912345678',
        validators=[validators.telefono_valido],
        required=True
    )
    avisos_whatsapp = forms.BooleanField(required=False)
    avisos_correo = forms.BooleanField(required=False)
    consentimiento_uso_datos = forms.BooleanField(required=True, label=MENSAJE_LEY_DATOS)

    # Passwords
    password1 = forms.CharField(strip=False, widget=forms.widgets.PasswordInput)
    password2 = forms.CharField(strip=False, widget=forms.widgets.PasswordInput)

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

        if not cleaned.get('first_name'):
            raise ValidationError('Debes ingresar tu nombre')

        if not cleaned.get('last_name'):
            raise ValidationError('Debes ingresar tu apellido')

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

class FormRegistroGestion(forms.ModelForm):
    FORM_LAYOUT = Layout(
        'rol'
        'first_name',
        'last_name',
        'email',
        'rut',
        'password1',
        'password2',
        BtnSubmit(value="Crear Cuenta")
    )

    # Estos roles tienen acceso al sitio admin mediante is_staff=True
    ROLES_STAFF = [
        models.Usuario.Rol.ADMINISTRADOR,
        models.Usuario.Rol.ADMIN_SISTEMA,
    ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.layout = self.FORM_LAYOUT

    # Passwords
    password1 = forms.CharField(strip=False, widget=forms.widgets.PasswordInput)
    password2 = forms.CharField(strip=False, widget=forms.widgets.PasswordInput)

    class Meta:
        model = models.Usuario
        fields = ['first_name', 'last_name', 'email', 'rut', 'rol']
        widgets = {
            'email': forms.widgets.EmailInput,
        }

    def clean(self) -> dict[str, Any]:
        cleaned = super().clean()

        p1 = cleaned.get('password1')
        p2 = cleaned.get('password2')

        if p1 is None or p2 is None:
            raise ValidationError('Debes ingresar una contraseña')

        if p1 != p2:
            raise ValidationError('Las contraseñas no coinciden')

        if not cleaned.get('first_name'):
            raise ValidationError('Debes ingresar tu nombre')

        if not cleaned.get('last_name'):
            raise ValidationError('Debes ingresar tu apellido')

        return cleaned

    @transaction.atomic
    def save(self, commit: bool = True) -> Any:
        usuario : models.Usuario = super().save(commit=False)

        usuario.username = usuario.email
        usuario.is_staff = usuario.rol in self.ROLES_STAFF
        usuario.is_superuser = usuario.is_staff
        usuario.set_password(self.cleaned_data['password1'])

        if commit:
            usuario.save()
            self.save_m2m()

        return self

class FormLogin(AuthenticationForm):
    FORM_LAYOUT = Layout(
        'username',
        'password',
        BtnSubmit(value='Ingresar')
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.layout = self.FORM_LAYOUT