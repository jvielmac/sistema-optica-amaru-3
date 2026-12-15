from django import forms
from crispy_forms.bootstrap import StrictButton
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit

class SubmitButton:
    """Agrega un boton de submit a Crispy forms."""
    def _agregar_boton(self, button_text : str, layout):
        helper = FormHelper()
        helper.form_method = "post"

        helper.layout = Layout(
            *layout,
            Submit("submit", button_text, css_class="btn btn-login w-100 mt-2"),
        )

        return helper