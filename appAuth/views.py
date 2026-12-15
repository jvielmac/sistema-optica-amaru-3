from django.contrib.auth.forms import AuthenticationForm
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import AccessMixin
from django.urls import reverse_lazy

from django.views.generic import FormView

from . import forms
from appAuth.models import Usuario


class LoginCliente(LoginView):
    http_method_names = ['get', 'post', 'options']
    template_name = 'appAuth/clientes.html'
    form_class = forms.FormLogin

    def get_redirect_url(self) -> str:
        return '/clientes/home/'

    def form_valid(self, form: AuthenticationForm) -> HttpResponse:
        response = super().form_valid(form)
        usuario : Usuario = form.get_user()

        if usuario.es_gestion:
            return self.form_invalid(form)

        return response


class LoginGestion(LoginView):
    http_method_names = ['get', 'post', 'options']
    template_name = 'appAuth/gestion.html'
    form_class = forms.FormLogin

    def get_redirect_url(self) -> str:
        return '/gestion/home/'

    def form_valid(self, form: AuthenticationForm) -> HttpResponse:
        response = super().form_valid(form)
        usuario : Usuario = form.get_user()

        if not usuario.es_gestion:
            return self.form_invalid(form)

        return response


class Logout(LogoutView):
    http_method_names = ['get', 'post', 'options']

    def get_redirect_url(self) -> str:
        usuario = self.request.user
        return '/gestion/home/' if usuario.es_gestion else '/clientes/home/'


class RegistroCliente(FormView):
    success_url = '/clientes/home'
    template_name = 'appAuth/registro.html'
    http_method_names = ['get', 'post', 'options']
    form_class = forms.FormRegistroCliente

    def form_valid(self, form: forms.FormRegistroCliente) -> HttpResponse:
        form.save()
        return super().form_valid(form)


def redirect_root(request):
    return redirect('/clientes')

## Proteccion de vistas

class RequerirRolesBaseMixin(AccessMixin):
    roles_permitidos = []

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        if request.user.rol not in self.roles_permitidos:
            return self.handle_no_permission()
        return super().dispatch(request, *args, **kwargs)


class RequerirClienteMixin(RequerirRolesBaseMixin):
    roles_permitidos = [Usuario.Rol.CLIENTE]


class RequerirGestionMixin(RequerirRolesBaseMixin):
    roles_permitidos = [
        rol for rol in Usuario.Rol.choices
        if rol != Usuario.Rol.CLIENTE
    ]