from django.shortcuts import render
from django.views.generic import ListView, DetailView
from appAuth.views import RequerirClienteMixin, RequerirGestionMixin

from appDatos import models

class Catalogo(ListView):
    template_name = 'appUsuarios/catalogo.html'
    queryset = models.CatalogoArmazones.objects.all()
    http_method_names = ['get']
    paginate_by = 15


class CatalogoDetalle(DetailView):
    template_name = 'appUsuarios/catalogo-detalle.html'
    model = models.CatalogoArmazones
    http_method_names = ['get']
