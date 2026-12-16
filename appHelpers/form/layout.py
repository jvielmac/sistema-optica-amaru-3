from crispy_forms import layout

class BtnSubmit(layout.Submit):
    def __init__(self, name=None, value='Submit', *, css_id=None, css_class='btn btn-login w-100 mt-3', template=None, **kwargs):
        super().__init__('submit', value, css_id=css_id, css_class=css_class, template=template, **kwargs)