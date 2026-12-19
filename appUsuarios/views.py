from typing import Any

from django.forms.forms import BaseForm
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, FormView, View
from appAuth.views import RequerirClienteMixin, RequerirGestionMixin
from django.urls import reverse_lazy
from django.db import transaction

from appDatos import models
from appUsuarios import forms

class Catalogo(ListView):
    template_name = 'appUsuarios/catalogo.html'
    queryset = models.CatalogoArmazones.objects.all()
    http_method_names = ['get']
    paginate_by = 15


class CatalogoDetalle(DetailView):
    template_name = 'appUsuarios/catalogo-detalle.html'
    model = models.CatalogoArmazones
    http_method_names = ['get']


class SolicitudOT(FormView):
    template_name = 'appUsuarios/solicitud-fabricacion.html'
    form_class = forms.FormSolicitudOT
    http_method_names = ['get', 'post']
    success_url = reverse_lazy('usuarios:catalogo-lista')

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['armazon'] = models.CatalogoArmazones.objects.get(pk=self.kwargs['pk_armazon'])
        return context

    @transaction.atomic
    def form_valid(self, form: Any) -> HttpResponse:
        response = super().form_valid(form)

        cleaned_data = form.cleaned_data

        ultima_orden = models.OrdenTrabajo.objects.order_by(
            '-numero_orden'
        ).first()

        ultimo_nro_orden = 0 if ultima_orden is None else ultima_orden.numero_orden

        orden = models.OrdenTrabajo(
            numero_orden = ultimo_nro_orden + 1,
            receta_es_externa = cleaned_data['receta_es_externa'],
            proposito_lentes = cleaned_data['proposito_lentes'],
            tipo_cristal = cleaned_data['tipo_cristal'],
            estado = models.OrdenTrabajo.Estado.SOLICITUD_RECIBIDA,
            observaciones = cleaned_data['observaciones'],
            cliente = self.request.user,
        )

        if cleaned_data['receta']:
            orden.receta = cleaned_data['receta']

        orden.save()

        cotizacion = models.Cotizacion(
            orden_trabajo = orden,
            armazon = self.get_context_data()['armazon'],
            precio_cristal = 0,
            cantidad = cleaned_data['cantidad'],
            monto_cubierto_convenio = 0,
            estado = models.Cotizacion.Estado.BORRADOR,
        )


        if cleaned_data['convenio'] is not None:
            solicitud = models.SolicitudConvenio(
                convenio = cleaned_data['convenio'],
                estado = models.SolicitudConvenio.Estado.PENDIENTE,
            ).save()

            cotizacion.solicitud_convenio = solicitud

        cotizacion.save()

        cotizacion.tratamientos_cristal.set(cleaned_data['tratamientos_cristal'])

        return response
