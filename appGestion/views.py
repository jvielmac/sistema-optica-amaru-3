from typing import Any

from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import View, DetailView, ListView, UpdateView

from appAuth.views import RequerirGestionMixin
from appDatos import models
from appGestion import forms


class DetalleOT(RequerirGestionMixin, DetailView):
    template_name = 'appGestion/ot-detalle.html'
    model = models.OrdenTrabajo
    http_method_names = ['get', 'post']

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)

        ot = self.get_object()
        cotizacion = ot.cotizacion
        solicitud_convenio = cotizacion.solicitud_convenio

        context['usuario'] = self.request.user
        context['form_orden'] = forms.OrdenTrabajoForm(instance=ot)
        context['form_convenio'] = forms.SolicitudConvenioForm(instance=solicitud_convenio)
        context['form_cotizacion'] = forms.CotizacionForm(instance=cotizacion)

        return context


class ListarOT(RequerirGestionMixin, ListView):
    http_method_names = ['get']
    model = models.OrdenTrabajo
    template_name = 'appGestion/ot-lista.html'

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['usuario'] = self.request.user
        return context


class EnviarCotizacion(RequerirGestionMixin, View):
    http_method_names = ['post']

    def post(self, request, pk_cot):
        cotizacion = models.Cotizacion.objects.get(pk=pk_cot)
        Estados = models.Cotizacion.Estado
        if (cotizacion.estado == Estados.BORRADOR or cotizacion.estado == Estados.RECHAZADA):
            cotizacion.cambiar_estado(Estados.PAGO_PENDIENTE)
            ot = cotizacion.orden_trabajo
            ot.cambiar_estado(models.OrdenTrabajo.Estado.COTIZACION_PENDIENTE)

            cotizacion.save()
            ot.save()

        return redirect('gestion:detalle-ot', pk=cotizacion.orden_trabajo.pk)


class AceptarPago(RequerirGestionMixin, View):
    http_method_names = ['post']
    def post(self, request, pk_cot):
        cotizacion = models.Cotizacion.objects.get(pk=pk_cot)
        Estados = models.Cotizacion.Estado
        if (cotizacion.estado == Estados.PAGO_EN_REVISION and cotizacion.aceptada):
            cotizacion.cambiar_estado(Estados.PAGO_APROBADO)
            cotizacion.save()

        return redirect('gestion:detalle-ot', pk=cotizacion.orden_trabajo.pk)


class EditarPostBase(View):
    http_method_names = ['post']

    # model y form_class son iguales a UpdateView
    model = None
    form_class = None

    def get_ot_pk(self, obj):
        return

    def post(self, *args, **kwargs):
        obj = get_object_or_404(self.model, pk=self.kwargs['pk'])
        form = self.form_class(self.request.POST, instance=obj)
        if form.is_valid():
            form.save()

        return redirect("gestion:detalle-ot", pk=self.get_ot_pk(obj))


class EditarCotizacion(RequerirGestionMixin, EditarPostBase):
    http_method_names = ['post']
    model = models.Cotizacion
    form_class = forms.CotizacionForm

    def get_ot_pk(self, obj):
        return obj.orden_trabajo.pk


class EditarOrdenTrabajo(RequerirGestionMixin, EditarPostBase):
    http_method_names = ['post']
    model = models.OrdenTrabajo
    form_class = forms.OrdenTrabajoForm

    def get_ot_pk(self, obj):
        return obj.pk


class EditarSolicitudConvenio(RequerirGestionMixin, EditarPostBase):
    http_method_names = ['post']
    model = models.SolicitudConvenio
    form_class = forms.SolicitudConvenioForm

    def get_ot_pk(self, obj):
        return obj.cotizacion.orden_trabajo.pk

class EditarPostventa(RequerirGestionMixin, UpdateView):
    http_method_names = ['get', 'post']
    model = models.OrdenPostventa
    form_class = forms.OrdenPostventaForm
    template_name = 'appGestion/opv-editar.html'

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['usuario'] = self.request.user
        return context

class ListarPostventa(RequerirGestionMixin, ListView):
    http_method_names = ['get']
    model = models.OrdenPostventa
    template_name = 'appGestion/opv-lista.html'

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['usuario'] = self.request.user
        return context