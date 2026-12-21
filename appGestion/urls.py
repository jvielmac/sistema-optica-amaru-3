"""
URL configuration for appGestion.
"""
from django.urls import path

from appGestion.views import *

app_name = 'gestion'

urlpatterns = [
    path('orden-trabajo/<int:pk>/', DetalleOT.as_view(), name='detalle-ot'),
    path('orden-trabajo/', ListarOT.as_view(), name='lista-ot'),

    path('cotizacion/<int:pk_cot>/enviar/', EnviarCotizacion.as_view(), name='cotizacion-enviar'),
    path('cotizacion/<int:pk_cot>/aceptar/', AceptarPago.as_view(), name='cotizacion-aceptar'),
    path('cotizacion/<int:pk>/editar', EditarCotizacion.as_view(), name='cotizacion-editar'),
    path('orden-trabajo/<int:pk>/editar', EditarOrdenTrabajo.as_view(), name='ot-editar'),
    path('solicitud-convenio/<int:pk>/editar', EditarSolicitudConvenio.as_view(), name='solicitud-convenio-editar'),

    path('orden-postventa/<int:pk>', EditarPostventa.as_view(), name='opv-detalle'),
    path('orden-postventa/', ListarPostventa.as_view(), name='opv-lista'),

]
