from typing import Any
from django import forms
from django.core.exceptions import ValidationError
from crispy_forms.layout import Layout, Div, HTML
from crispy_forms.helper import FormHelper
from cloudinary.forms import CloudinaryJsFileField, C
from django.conf import settings

from appDatos import models

from appHelpers.form.layout import BtnSubmit


class FormSolicitudOT(forms.Form):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.layout = Layout(
            Div(
                'cantidad',
                'tipo_cristal',
                'tratamientos_cristal',
                css_id='seccion-caracteristicas',
                css_class='border rounded p-3 mb-3',
            ),
            Div(
                'receta',
                'receta_es_externa',
                'proposito_lentes',
                'observaciones',
                css_id='seccion-info',
                css_class='border rounded p-3 mb-3'
            ),
            Div(
                'convenio',
                css_id='seccion-convenio',
                css_class='border rounded p-3 mb-3'
            ),
            BtnSubmit(value="Solicitar Lentes", css_class='btn btn-naranja w-100 mt-3')
        )

    class Meta:
        fields = '__all__'

    receta = CloudinaryJsFileField(options={'folder': 'documentos'}, required=False)

    receta_es_externa = forms.BooleanField(initial=False, label='Es una receta externa.', required=False)

    proposito_lentes = forms.CharField(
        required = True,
        label = 'Propósito de los lentes solicitados.',
    )

    tipo_cristal = forms.ChoiceField(
        choices=models.OrdenTrabajo.TiposCristales.choices,
        widget=forms.widgets.Select
    )

    observaciones = forms.CharField(widget=forms.widgets.Textarea, required=False)

    # SolicitudConvenio
    convenio = forms.ModelChoiceField(
        queryset=models.Convenio.objects.all(),
        required=False,
        empty_label='Sin convenio',
        label='Solicitar convenio',
    )

    # Cotizacion
    tratamientos_cristal = forms.ModelMultipleChoiceField(
        queryset=models.TratamientoCristal.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple,
        label="Tratamientos de cristal",
    )

    cantidad = forms.IntegerField(min_value=1, required=True, initial=1)



class FormSolicitudPostventa(forms.Form):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.layout = Layout(
            Div(
                'cantidad',
                'tipo_cristal',
                'tratamientos_cristal',
                css_id='seccion-caracteristicas',
                css_class='border rounded p-3 mb-3',
            ),
            Div(
                'receta',
                'receta_es_externa',
                'proposito_lentes',
                'observaciones',
                css_id='seccion-info',
                css_class='border rounded p-3 mb-3'
            ),
            Div(
                'convenio',
                css_id='seccion-convenio',
                css_class='border rounded p-3 mb-3'
            ),
            BtnSubmit(value="Solicitar Lentes", css_class='btn btn-naranja w-100 mt-3')
        )

    class Meta:
        fields = '__all__'

    receta = CloudinaryJsFileField(options={'folder': 'documentos'}, required=False)

    receta_es_externa = forms.BooleanField(initial=False, label='Es una receta externa.', required=False)

    proposito_lentes = forms.CharField(
        required = True,
        label = 'Propósito de los lentes solicitados.',
    )

    tipo_cristal = forms.ChoiceField(
        choices=models.OrdenTrabajo.TiposCristales.choices,
        widget=forms.widgets.Select
    )

    observaciones = forms.CharField(widget=forms.widgets.Textarea, required=False)

    # SolicitudConvenio
    convenio = forms.ModelChoiceField(
        queryset=models.Convenio.objects.all(),
        required=False,
        empty_label='Sin convenio',
        label='Solicitar convenio',
    )

    # Cotizacion
    tratamientos_cristal = forms.ModelMultipleChoiceField(
        queryset=models.TratamientoCristal.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple,
        label="Tratamientos de cristal",
    )

    cantidad = forms.IntegerField(min_value=1, required=True, initial=1)