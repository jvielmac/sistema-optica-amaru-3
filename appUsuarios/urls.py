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
    path('', HomeClientes.as_view(), name='home'),
    path('detalle-orden/ot/<int:pk>/', DetalleOT.as_view(), name='detalle-ot'),

    path('cotizacion/<int:pk_cot>/aceptar', AceptarCotizacion.as_view(), name='cotizacion-aceptar'),
    path('cotizacion/<int:pk_cot>/rechazar', RechazarCotizacion.as_view(), name='cotizacion-rechazar'),
]
