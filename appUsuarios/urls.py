"""
URL configuration for appUsuarios.
"""
from django.urls import path

from appUsuarios.views import *

app_name = 'usuarios'

urlpatterns = [
    path('catalogo/', Catalogo.as_view(), name='catalogo-lista'),
    path('catalogo/<int:pk>/', CatalogoDetalle.as_view(), name='catalogo'),
    path('catalogo/<int:pk_armazon>/solicitar/', SolicitudOT.as_view(), name='solicitud-ot'),
]
