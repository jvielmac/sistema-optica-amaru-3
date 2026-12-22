# forms.py
from typing import Any

from django import forms
from django.urls import reverse
from crispy_forms.bootstrap import PrependedText, StrictButton
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Div, Field, HTML, Layout
from django.db import transaction

from appDatos.models import Cotizacion, OrdenTrabajo, SolicitudConvenio, OrdenPostventa


class OrdenTrabajoForm(forms.ModelForm):
    class Meta:
        model = OrdenTrabajo
        fields = ["estado", "laboratorio", "observaciones"]
        labels = {
            "estado": "Estado",
            "laboratorio": "Laboratorio",
            "observaciones": "Observaciones",
        }
        widgets = {
            "observaciones": forms.Textarea(
                attrs={
                    "rows": 3,
                    "placeholder": "Agrega observaciones sobre la orden...",
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = "post"
        self.helper.form_class = "ot-detalle-form mb-4"
        if self.instance and self.instance.pk:
            self.helper.form_action = reverse(
                "gestion:ot-editar", args=[self.instance.pk]
            )

        self.helper.layout = Layout(
            Field("estado"),
            HTML(
                """
                <dl class="ot-detalle-list mb-3">
                  <div class="ot-detalle-fila d-flex justify-content-between gap-3 py-3">
                    <dt class="text-muted fw-normal">Cliente</dt>
                    <dd class="text-dark fw-semibold text-end mb-0">{{ object.cliente.nombre_apellido }}</dd>
                  </div>
                  <div class="ot-detalle-fila d-flex justify-content-between gap-3 py-3">
                    <dt class="text-muted fw-normal">Tipo de cristal</dt>
                    <dd class="text-dark fw-semibold text-end mb-0">{{ object.get_tipo_cristal_display }}</dd>
                  </div>
                  <div class="ot-detalle-fila d-flex justify-content-between gap-3 py-3">
                    <dt class="text-muted fw-normal">Propósito de los lentes</dt>
                    <dd class="text-dark fw-semibold text-end mb-0">{{ object.proposito_lentes|default:"No especificado" }}</dd>
                  </div>
                  {% if object.receta %}
                  <div class="ot-detalle-fila d-flex justify-content-between gap-3 py-3">
                    <dt class="text-muted fw-normal">Receta</dt>
                     <dd class="text-dark fw-semibold text-end mb-0">
                        <a href="{% url 'get-documento' object.receta.pk %}">Ver receta</a>
                     </dd>
                    </div>
                  {% endif %}
                </dl>
                """
            ),
            Field("laboratorio"),
            Field("observaciones"),
            Div(
                StrictButton(
                    '<i class="fa-solid fa-floppy-disk me-1" aria-hidden="true"></i>Guardar orden',
                    type="submit",
                    name="guardar_orden",
                    css_class="btn-naranja btn-sm px-3 fw-semibold",
                ),
                css_class="d-flex justify-content-end mt-3",
            ),
        )

        self.fields['estado'].choices = [
            item for item in self.fields['estado'].choices
            if item[0] != ''
        ]

    @transaction.atomic
    def save(self, commit: bool = True) -> Any:
        ot = super().save(commit=False)

        if commit:
            ot.save()
            ot.cambiar_estado(self.cleaned_data['estado'])

        return ot


class SolicitudConvenioForm(forms.ModelForm):
    class Meta:
        model = SolicitudConvenio
        fields = ["estado"]
        labels = {
            "estado": "Estado",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = "post"
        self.helper.form_class = "ot-detalle-form"
        if self.instance and self.instance.pk:
            self.helper.form_action = reverse(
                "gestion:solicitud-convenio-editar", args=[self.instance.pk]
            )

        self.helper.layout = Layout(
            HTML(
                """
                <dl class="mb-3">
                  <div class="d-flex justify-content-between align-items-center gap-3 pb-2 border-bottom">
                    <dt class="text-muted fw-normal">Institución</dt>
                    <dd class="text-dark fw-semibold text-end mb-0">
                      {% if object.cotizacion.solicitud_convenio %}
                        {{ object.cotizacion.solicitud_convenio.convenio.nombre_institucion }}
                      {% else %}
                        No asignado
                      {% endif %}
                    </dd>
                  </div>
                </dl>
                """
            ),
            Field("estado"),
            Div(
                StrictButton(
                    '<i class="fa-solid fa-floppy-disk me-1" aria-hidden="true"></i>Guardar convenio',
                    type="submit",
                    name="guardar_convenio",
                    css_class="btn-naranja btn-sm px-3 fw-semibold",
                ),
                css_class="d-flex justify-content-end mt-3",
            ),
        )

        self.fields['estado'].choices = [
            item for item in self.fields['estado'].choices
            if item[0] != ''
        ]

    @transaction.atomic
    def save(self, commit: bool = True) -> Any:
        solicitud = super().save(commit=False)

        if commit:
            solicitud.save()
            solicitud.cambiar_estado(self.cleaned_data['estado'])

        return solicitud



class CotizacionForm(forms.ModelForm):
    class Meta:
        model = Cotizacion
        fields = ["precio_cristal", "monto_cubierto_convenio"]
        labels = {
            "estado": "Estado",
            "precio_cristal": "Cristales",
            "monto_cubierto_convenio": "Cubierto por convenio",
        }
        widgets = {
            "precio_cristal": forms.NumberInput(attrs={"min": 0}),
            "monto_cubierto_convenio": forms.NumberInput(attrs={"min": 0}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = "post"
        self.helper.form_class = "ot-detalle-form d-flex flex-column flex-grow-1"
        if self.instance and self.instance.pk:
            self.helper.form_action = reverse(
                "gestion:cotizacion-editar", args=[self.instance.pk]
            )

        self.helper.layout = Layout(
            HTML(
                """
                {% if object.cotizacion.armazon %}
                <dl class="ot-detalle-list mb-3">
                  <div class="ot-detalle-fila d-flex justify-content-between gap-3 py-3">
                    <dt class="text-muted fw-normal">
                      Armazón
                      <span class="d-block small text-secondary">
                        {{ object.cotizacion.armazon.marca }} {{ object.cotizacion.armazon.modelo }}
                      </span>
                    </dt>
                    <dd class="text-dark fw-semibold text-end mb-0">${{ object.cotizacion.armazon.precio }}</dd>
                  </div>
                </dl>
                {% endif %}
                """
            ),
            PrependedText("precio_cristal", "$", css_class="text-end"),
            HTML(
                """
                <dl class="ot-detalle-list mb-3">
                  {% if object.cotizacion.tratamientos_cristal.all %}
                  <div class="ot-detalle-fila py-3">
                    <dt class="text-muted fw-normal mb-2">Tratamientos</dt>
                    <ul class="list-unstyled mb-0 ot-tratamientos-list">
                      {% for tratamiento in object.cotizacion.tratamientos_cristal.all %}
                      <li class="d-flex justify-content-between gap-3 py-1">
                        <span class="small text-secondary">{{ tratamiento.nombre_tratamiento }}</span>
                        <span class="small fw-semibold text-dark">${{ tratamiento.precio }}</span>
                      </li>
                      {% endfor %}
                    </ul>
                  </div>
                  {% endif %}
                  <div class="ot-detalle-fila d-flex justify-content-between gap-3 py-3">
                    <dt class="text-muted fw-normal">Cantidad</dt>
                    <dd class="text-dark fw-semibold text-end mb-0">{{ object.cotizacion.cantidad }}</dd>
                  </div>
                  <div class="ot-detalle-fila d-flex justify-content-between gap-3 py-3">
                    <dt class="text-muted fw-normal">Subtotal</dt>
                    <dd class="text-dark fw-semibold text-end mb-0">${{ object.cotizacion.subtotal }}</dd>
                  </div>
                </dl>
                """
            ),
            PrependedText("monto_cubierto_convenio", "-$", css_class="text-end"),
            Div(
                HTML(
                    """
                    <div class="ot-detalle-total d-flex justify-content-between align-items-center pt-3 px-3 pb-3">
                      <span class="fw-semibold">Total a pagar</span>
                      <strong class="fs-4">${{ object.cotizacion.total }}</strong>
                    </div>
                    """
                ),
                Div(
                    StrictButton(
                        '<i class="fa-solid fa-floppy-disk me-1" aria-hidden="true"></i>Guardar cotización',
                        type="submit",
                        name="guardar_cotizacion",
                        css_class="btn-naranja btn-sm px-3 fw-semibold",
                    ),
                    css_class="d-flex justify-content-end mt-3",
                ),
                css_class="mt-auto pt-2",
            ),
        )


    def clean_precio_cristal(self):
        valor = self.cleaned_data.get("precio_cristal")
        if valor is not None and valor < 0:
            raise forms.ValidationError("El precio de los cristales no puede ser negativo.")
        return valor

    def clean_monto_cubierto_convenio(self):
        valor = self.cleaned_data.get("monto_cubierto_convenio")
        if valor is not None and valor < 0:
            raise forms.ValidationError("El monto cubierto no puede ser negativo.")
        return valor


class OrdenPostventaForm(forms.ModelForm):
    class Meta:
        model = OrdenPostventa
        exclude = ['producto', 'cliente', 'imagenes_producto']


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = "post"
        self.helper.form_class = "ot-detalle-form mb-4"
        self.helper.layout = Layout(
            'estado',
            'motivo',
            'descripcion_desperfecto',
            'accion_realizada',
            'laboratorio',
            StrictButton(
                '<i class="fa-solid fa-floppy-disk me-1" aria-hidden="true"></i>Guardar cotización',
                type="submit",
                name="guardar_orden",
                css_class="btn-naranja btn-sm px-3 fw-semibold",
            ),
        )
        self.fields['estado'].choices = [
            item for item in self.fields['estado'].choices
            if item[0] != ''
        ]

