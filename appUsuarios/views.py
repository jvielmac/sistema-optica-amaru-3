from typing import Any

from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect
from django.views.generic import ListView, DetailView, FormView, TemplateView, View
from appAuth.views import RequerirClienteMixin
from django.urls import reverse_lazy
from django.db import transaction
from django.core.exceptions import ValidationError

from appDatos import models
from appUsuarios import forms

class Catalogo(RequerirClienteMixin, ListView):
    template_name = 'appUsuarios/catalogo.html'
    queryset = models.CatalogoArmazones.objects.all()
    http_method_names = ['get']
    paginate_by = 15

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['usuario'] = self.request.user
        return context


class CatalogoDetalle(RequerirClienteMixin, DetailView):
    template_name = 'appUsuarios/catalogo-detalle.html'
    model = models.CatalogoArmazones
    http_method_names = ['get']

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['usuario'] = self.request.user
        return context


class SolicitudOT(RequerirClienteMixin, FormView):
    template_name = 'appUsuarios/solicitud-fabricacion.html'
    form_class = forms.FormSolicitudOT
    http_method_names = ['get', 'post']
    success_url = reverse_lazy('usuarios:catalogo-lista')

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['armazon'] = models.CatalogoArmazones.objects.get(pk=self.kwargs['pk_armazon'])
        context['usuario'] = self.request.user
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
            )

            solicitud.save()
            cotizacion.solicitud_convenio = solicitud

        cotizacion.save()

        cotizacion.tratamientos_cristal.set(cleaned_data['tratamientos_cristal'])

        return response


class SolicitudPostventa(RequerirClienteMixin, FormView):
    template_name = 'appUsuarios/solicitud-postventa.html'
    http_method_names = ['get', 'post']
    form_class = forms.FormSolicitudPostventa
    success_url = reverse_lazy('usuarios:catalogo-lista')

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['usuario'] = self.request.user
        return context

    @transaction.atomic
    def form_valid(self, form: Any) -> HttpResponse:
        response = super().form_valid(form)

        cleaned_data = form.cleaned_data

        ultima_orden = models.OrdenPostventa.objects.order_by(
            '-numero_orden'
        ).first()

        ultimo_nro_orden = 0 if ultima_orden is None else ultima_orden.numero_orden

        cliente = self.request.user

        ot_validas = [
            ot.numero_orden for ot in models.OrdenTrabajo.objects.filter(cliente=cliente)
        ]

        if cleaned_data['producto'] not in ot_validas:
            raise ValidationError('Esa orden de trabajo no corresponde a un producto tuyo')

        postventa = models.OrdenPostventa(
            numero_orden = ultimo_nro_orden + 1,
            estado = models.OrdenPostventa.Estado.SOLICITUD_RECIBIDA,
            cliente = cliente,
            producto = models.OrdenTrabajo.objects.get(numero_orden=cleaned_data['producto']),
            motivo = cleaned_data['motivo'],
            descripcion_desperfecto = cleaned_data['descripcion_desperfecto'],
            accion_realizada = '',
            laboratorio = ''
        )

        imagenes = cleaned_data['imagenes_producto']

        if imagenes is not None:
            for img in imagenes:
                img = models.Documento(archivo = img)
                img.save()
                postventa.imagenes_producto.add(img)

        postventa.save()

        return response


class HomeClientes(RequerirClienteMixin, TemplateView):
    template_name = 'appUsuarios/home.html'
    http_method_names = ['get']

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)

        # ordenes_postventa = models.OrdenPostventa.objects.filter(cliente=self.request.user)
        # context['ordenes_postventa'] = ordenes_postventa

        ordenes_trabajo = models.OrdenTrabajo.objects.filter(cliente=self.request.user)
        context['ordenes_trabajo'] = ordenes_trabajo

        context['total_listas'] = ordenes_trabajo.filter(
            estado = models.OrdenTrabajo.Estado.LISTO_RETIRO
        ).count()
        context['total_entregadas'] = ordenes_trabajo.filter(
            estado = models.OrdenTrabajo.Estado.RETIRADO
        ).count()
        context['total_activas'] = ordenes_trabajo.filter(
            estado__in = [
                models.OrdenTrabajo.Estado.SOLICITUD_RECIBIDA,
                models.OrdenTrabajo.Estado.COTIZACION_PENDIENTE,
                models.OrdenTrabajo.Estado.EN_MONTAJE,
                models.OrdenTrabajo.Estado.ENVIADO_A_TALLER,
            ]
        ).count()
        context['usuario'] = self.request.user
        return context


class DetalleOT(RequerirClienteMixin, DetailView):
    template_name = 'appUsuarios/ot-detalle.html'
    model = models.OrdenTrabajo
    http_method_names = ['get']

    def dispatch(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        if request.user != self.get_object().cliente:
            return self.handle_no_permission()
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['usuario'] = self.request.user
        return context


class NotificarPagoPost(RequerirClienteMixin, View):
    http_method_names = ['post']

    def post(self, ot_pk):
        ot = models.OrdenTrabajo.objects.get(pk=ot_pk)
        ot.cotizacion.aceptada = True
        ot.cotizacion.estado = models.Cotizacion.Estado.PAGO_EN_REVISION
        return redirect('ot-detalle', ot_pk)

class AceptarCotizacion(RequerirClienteMixin, View):
    http_method_names = ['post']
    def post(self, request, pk_cot):
        cotizacion = models.Cotizacion.objects.get(pk=pk_cot)
        Estados = models.Cotizacion.Estado
        if (cotizacion.estado == Estados.PAGO_PENDIENTE):
            cotizacion.cambiar_estado(models.Cotizacion.Estado.PAGO_EN_REVISION)
            cotizacion.aceptada = True
            cotizacion.save()

        return redirect('usuarios:detalle-ot', pk=cotizacion.orden_trabajo.pk)


class RechazarCotizacion(RequerirClienteMixin, View):
    http_method_names = ['post']
    def post(self, request, pk_cot):
        cotizacion = models.Cotizacion.objects.get(pk=pk_cot)
        Estados = models.Cotizacion.Estado
        if (cotizacion.estado == Estados.PAGO_EN_REVISION):
            cotizacion.cambiar_estado(Estados.RECHAZADA)
            cotizacion.save()

        return redirect('usuarios:detalle-ot', pk=cotizacion.orden_trabajo.pk)
