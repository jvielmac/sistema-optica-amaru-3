
from django.http import HttpRequest, HttpResponse
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import AccessMixin
from django.urls import reverse_lazy

from django.views.generic import FormView

from appAuth import forms
from appAuth.models import Usuario


class Login(LoginView):
    http_method_names = ['get', 'post', 'options']
    template_name = 'appAuth/clientes.html'
    form_class = forms.FormLogin

    def get_default_redirect_url(self) -> str:
        if self.request.user.es_gestion:
            return reverse_lazy('gestion:lista-ot')

        return reverse_lazy('usuarios:home')


class Logout(LogoutView):
    http_method_names = ['get', 'post', 'options']
    next_page = '/'


class RegistroCliente(FormView):
    success_url = '/clientes/'
    template_name = 'appAuth/registro.html'
    http_method_names = ['get', 'post', 'options']
    form_class = forms.FormRegistroCliente

    def form_valid(self, form: forms.FormRegistroCliente) -> HttpResponse:
        form.save()
        return super().form_valid(form)

## Proteccion de vistas

class RequerirRolesBaseMixin(AccessMixin):
    roles = []

    # 'permitir' permite acceso todos los roles de la
    #            lista y prohibe acceso a los demás
    # 'prohibir' prohibe acceso todos los roles de la
    #            lista y permite acceso a los demás
    PERMITIR = 'permitir'
    PROHIBIR = 'prohibir'

    regla = PERMITIR

    def dispatch(self, request, *args, **kwargs):
        en_roles = request.user.rol in self.roles

        if not request.user.is_authenticated:
            return self.handle_no_permission()

        if en_roles and self.regla == self.PROHIBIR:
            return self.handle_no_permission()
        elif not en_roles and self.regla == self.PERMITIR:
            return self.handle_no_permission()

        return super().dispatch(request, *args, **kwargs)


class RequerirClienteMixin(RequerirRolesBaseMixin):
    roles = [Usuario.Rol.CLIENTE]


class RequerirGestionMixin(RequerirRolesBaseMixin):
    roles = [Usuario.Rol.CLIENTE]
    regla = RequerirRolesBaseMixin.PROHIBIR