"""
URL configuration for appUsuarios.
"""
from django.urls import path

from appUsuarios.views import *

from django.http import HttpResponse

app_name = 'usuarios'

urlpatterns = [
    path('catalogo/', Catalogo.as_view(), name='catalogo-lista'),
    path('postventa/', SolicitudPostventa.as_view(), name='postventa'),
    path('catalogo/<int:pk>/', CatalogoDetalle.as_view(), name='catalogo'),
    path('catalogo/<int:pk_armazon>/solicitar/', SolicitudOT.as_view(), name='solicitud-ot'),
    path('home/', HomeClientes.as_view(), name='home'),
    path('detalle-orden/ot/<int:numero_orden>/', lambda rq, numero_orden: HttpResponse(f'usuarios:cotizaciones {numero_orden}'), name='detalle-ot')
]
