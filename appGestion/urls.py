"""
URL configuration for appGestion.
"""
from django.urls import path

from appGestion.views import *

app_name = 'gestion'

urlpatterns = [
    path('', HomeGestion.as_view(), name='home'),
]
