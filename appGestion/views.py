from typing import Any

from django.shortcuts import render
from django.views.generic import TemplateView
from django.http import HttpResponse

from appAuth.views import RequerirClienteMixin, RequerirGestionMixin

class HomeGestion(RequerirGestionMixin, TemplateView):
    template_name = 'gestion-base.html'

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['usuario'] = self.request.user
        return context