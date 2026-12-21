import requests
from cloudinary.utils import private_download_url
from django.http import HttpResponse
from django.views.generic import View

from appDatos import models


def responder_documento(documento):
    """Entrega un documento privado de Cloudinary sin revelar su URL firmada.
    IMPORTANTE: quien llama debe revisar antes que la persona tiene permiso para verlo."""
    try:
        # Descarga por API: Cloudinary bloquea por defecto los PDF en sus enlaces normales
        url_firmada = private_download_url(
            documento.archivo.public_id,
            '',   # formato original
            resource_type=documento.archivo.resource_type,
            type='authenticated',
        )
        respuesta = requests.get(url_firmada, timeout=15)
        respuesta.raise_for_status()
    except (requests.RequestException, ValueError):   # ValueError: faltan las claves de Cloudinary
        return HttpResponse('No se pudo obtener el documento.', status=502, content_type='text/plain; charset=utf-8')
    return HttpResponse(
        respuesta.content,
        content_type=respuesta.headers.get('Content-Type', 'application/octet-stream'),
        headers={'Cache-Control': 'private, no-store'},
    )


class GetDocumento(View):
    http_method_names = ['post']

    def post(self, request, pk):
        documento = models.Documento.objects.get(pk=pk)
        return responder_documento(documento)