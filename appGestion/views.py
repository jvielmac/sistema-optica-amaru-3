from django.shortcuts import render
from django.views.generic import View
from django.http import HttpResponse

from appAuth.views import RequerirClienteMixin, RequerirGestionMixin

class HomeGestion(RequerirGestionMixin, View):
    def get(self, request):
        return HttpResponse('<h1>Home de GESTION</h1>')

class HomeCliente(RequerirClienteMixin, View):
    def get(self, request):
        return HttpResponse('<h1>Home de CLIENTE</h1>')