"""
URL configuration for appUsuarios.
"""
from django.urls import path

from appUsuarios.views import *

app_name = 'usuarios'

urlpatterns = [
    path('catalogo/', Catalogo.as_view(), name='catalogo'),
]
