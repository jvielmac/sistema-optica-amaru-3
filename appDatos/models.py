from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models, transaction
from cloudinary.models import CloudinaryField

from appAuth.models import Usuario
from appAuth.validators import rut_valido
from appDatos.validators import *


##### CLASES AUXILIARES #####

class HistorialEstadoMixin:
    @transaction.atomic
    def save(self, *args, **kwargs):
        es_nuevo = self._state.adding
        super().save(*args, **kwargs)

        if es_nuevo and getattr(self, "estado", None):
            RegistroEstado.objects.create(
                estado=self.estado,
                modelo_objeto=self._meta.label_lower,
                pk_objeto=self.pk,
            )

    @transaction.atomic
    def cambiar_estado(self, nuevo_estado: str) -> None:
        if self.pk is None:
            raise ValueError("Guarda el objeto antes de cambiar su estado")

        campo = self._meta.get_field("estado")
        nuevo_estado = campo.clean(nuevo_estado, self)

        if self.estado == nuevo_estado:
            return

        self.estado = nuevo_estado
        self.save(update_fields=["estado"])

        RegistroEstado.objects.create(
            estado=nuevo_estado,
            modelo_objeto=self._meta.label_lower,
            pk_objeto=self.pk,
        )

    @property
    def historial(self):
        return RegistroEstado.objects.filter(
            modelo_objeto=self._meta.label_lower,
            pk_objeto=self.pk,
        ).order_by('-fecha')

##### FIN CLASES AUXILIARES #####


class Convenio(models.Model):
    nombre_institucion = models.CharField(max_length=150)
    dto_lente_completo = models.PositiveSmallIntegerField(validators=[MaxValueValidator(100)])
    dto_armazones = models.PositiveSmallIntegerField(validators=[MaxValueValidator(100)])
    dto_lente_sol = models.PositiveSmallIntegerField(validators=[MaxValueValidator(100)])
    dto_lente_seguridad_neutro = models.PositiveSmallIntegerField(validators=[MaxValueValidator(100)])
    dto_lente_seguridad_graduado = models.PositiveSmallIntegerField(validators=[MaxValueValidator(100)])

    def __str__(self):
        return self.nombre_institucion

    def __repr__(self):
        return f"{self._meta.label}({self.__str__()})"


# Certificaciones, Colores de armazón y Características unidas en un solo modelo
class AtributoArmazon(models.Model):

    class Meta:
        ordering = ['tipo', 'valor']

    class Tipo(models.TextChoices):
        CARACTERISTICA = 'Característica', 'Característica'
        COLOR = 'Color', 'Color'
        CERTIFICACION = 'Certificación', 'Certificación'

    tipo = models.CharField(max_length=30, choices=Tipo.choices)
    valor = models.CharField(max_length=150)

    # Usado para indicar información adicional, por ejemplo códigos de color.
    valor_extra = models.CharField(max_length=40, null=True, blank=True, default=None)

    def __str__(self):
        return f"{self.valor[:50]}..." if len(self.valor) > 50 else self.valor

    def __repr__(self):
        return f"{self._meta.label}.{self.tipo}({self.__str__()})"

    class Meta:
        verbose_name = 'Atributo de armazón'
        verbose_name_plural = 'Atributos de armazón'


class Documento(models.Model):
    archivo = CloudinaryField(
        'documentos',
        resource_type='auto',
        unique_filename=True,
        type='authenticated',
        null=True, blank=True
    )
    fecha_documento = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.archivo.public_id if self.archivo else ""

    def __repr__(self):
        return f"{self._meta.label}({self.__str__()})"


class ImagenCatalogo(models.Model):
    archivo = CloudinaryField(
        'catalogo',
        resource_type='image',
        unique_filename=True,
        null=True, blank=True
    )

    def __str__(self):
        return self.archivo.public_id if self.archivo else ""

    def __repr__(self):
        return f"{self._meta.label}({self.__str__()})"

    class Meta:
        verbose_name = 'Imagen de catálogo'
        verbose_name_plural = 'Imágenes de catálogo'


class CatalogoArmazones(models.Model):
    class TiposArmazon(models.TextChoices):
        OPTICOS = 'Ópticos', 'Ópticos'
        DE_SEGURIDAD = 'De seguridad', 'De seguridad'
        DE_SOL = 'De sol', 'De sol'

    marca = models.CharField(max_length=80)
    modelo = models.CharField(max_length=80)
    atributos = models.ManyToManyField(AtributoArmazon, blank=True)
    tipo_armazon = models.CharField(max_length=30, choices=TiposArmazon.choices)
    material = models.CharField(max_length=80)
    precio = models.IntegerField(validators=[numero_no_negativo])
    imagenes = models.ManyToManyField(ImagenCatalogo, blank=True)

    def __str__(self):
        return self.modelo

    def __repr__(self):
        return f"{self._meta.label}({self.__str__()})"

    @property
    def colores(self):
        return self.atributos.filter(tipo=AtributoArmazon.Tipo.COLOR)

    @property
    def caracteristicas(self):
        return self.atributos.filter(tipo=AtributoArmazon.Tipo.CARACTERISTICA)

    @property
    def certificaciones(self):
        return self.atributos.filter(tipo=AtributoArmazon.Tipo.CERTIFICACION)

    class Meta:
        verbose_name = 'Armazón'
        verbose_name_plural = 'Armazones'


class TratamientoCristal(models.Model):
    nombre_tratamiento = models.CharField(max_length=80)
    precio = models.IntegerField(validators=[numero_no_negativo])

    def __str__(self):
        return self.nombre_tratamiento

    def __repr__(self):
        return f"{self._meta.label}({self.__str__()})"

    class Meta:
        verbose_name = 'Tratamiento de cristal'
        verbose_name_plural = 'Tratamientos de cristal'


class RegistroEstado(models.Model):
    class Meta:
        ordering = ['-fecha']
        indexes = [
            models.Index(fields=['modelo_objeto', 'pk_objeto']),
        ]

    estado = models.CharField(max_length=50)
    fecha = models.DateTimeField(auto_now_add=True)
    modelo_objeto = models.CharField(max_length=100)
    pk_objeto = models.BigIntegerField()


class Entrega(models.Model):
    # 12 caracteres: formato 12.345.678-5
    rut_receptor = models.CharField(max_length=12, validators=[rut_valido])
    nombre_receptor = models.CharField(max_length=150)
    receptor_es_titular = models.BooleanField()
    firma = models.OneToOneField(Documento, null=True, blank=True, on_delete=models.SET_NULL)
    fecha_de_entrega = models.DateField(auto_now_add=True, null=True)
    prueba_vision = models.BooleanField(default=False)
    observaciones = models.CharField(max_length=500, blank=True, default='')

    def __repr__(self):
        return f"{self._meta.label}({self.pk})"


class OrdenTrabajo(HistorialEstadoMixin, models.Model):
    class Estado(models.TextChoices):
        # Solicitud recibida después de que el cliente completa el formulario.
        SOLICITUD_RECIBIDA = 'Solicitud recibida', 'Solicitud recibida'

        # Esperando la resolución de la cotización
        COTIZACION_PENDIENTE = 'Cotización Pendiente', 'Cotización Pendiente'

        # Se inicia la fabricación
        ENVIADO_A_TALLER = 'Enviado a taller', 'Enviado a taller'
        EN_MONTAJE = 'En montaje', 'En montaje'

        # Los lentes están listos
        LISTO_RETIRO = 'Listo para retiro', 'Listo para retiro'
        RETIRADO = 'Lentes retirados', 'Lentes retirados'

        # La óptica decidió que la orden no será completada
        CANCELADA = 'Cancelada', 'Cancelada'

    class TiposCristales(models.TextChoices):
        MONOFOCALES = 'Monofocales', 'Monofocales'
        BIFOCALES = 'Bifocales', 'Bifocales'
        MULTIFOCALES = 'Multifocales', 'Multifocales'
        SIN_RECETA = 'Sin Receta', 'Sin Receta'

    numero_orden = models.BigIntegerField(unique=True, blank=False)
    receta = models.ForeignKey(Documento, null=True, blank=True, on_delete=models.SET_NULL)
    receta_es_externa = models.BooleanField()
    proposito_lentes = models.CharField(max_length=80)
    tipo_cristal = models.CharField(max_length=30, choices=TiposCristales.choices)
    estado = models.CharField(max_length=60, choices=Estado.choices)
    laboratorio = models.CharField(max_length=150, null=True, blank=True)
    observaciones = models.CharField(max_length=500, blank=True, default='')
    cliente = models.ForeignKey(
        Usuario,
        blank=True, null=True,
        on_delete=models.SET_NULL,
        validators=[usuario_cliente]
    )
    entrega = models.OneToOneField(
        Entrega,
        null=True, blank=True,
        on_delete=models.SET_NULL,
    )

    def __repr__(self):
        return f"{self._meta.label}({self.numero_orden})"


class SolicitudConvenio(HistorialEstadoMixin, models.Model):
    class Estado(models.TextChoices):
        PENDIENTE = 'Pendiente', 'En revisión'
        APROBADO = 'Aprobado', 'Aprobado'
        RECHAZADO = 'Rechazado', 'Rechazado'

    convenio = models.ForeignKey(Convenio, null=True, blank=True, on_delete=models.SET_NULL)
    fecha_resolucion = models.DateTimeField(null=True, blank=True, default=None)
    estado = models.CharField(max_length=30, choices=Estado.choices)
    observaciones = models.CharField(max_length=500, blank=True, default='')
    resuelto_por = models.ForeignKey(
        Usuario,
        null=True, blank=True,
        on_delete=models.SET_NULL,
        validators=[usuario_gestion]
    )

    def __repr__(self):
        return f"{self._meta.label}({self.pk})"


class Cotizacion(HistorialEstadoMixin, models.Model):
    class Estado(models.TextChoices):
        # Visible solo para gestión, gestión aún puede modificar la cotización.
        BORRADOR = 'Borrador', 'Borrador'

        # Visible para el cliente, gestión no puede hacer cambios.
        ENVIADA = 'Enviada', 'Enviada'

        # El cliente debe hacer una transferencia a la óptica.
        PAGO_PENDIENTE = 'Pago pendiente', 'Pago pendiente'

        # El cliente notifica que ha hecho la transferencia.
        PAGO_EN_REVISION = 'Pago en revisión', 'Pago en revisión'

        # La óptica reconoce que recibió el pago, la orden se puede ejecutar.
        PAGO_APROBADO = 'Pago aprobado', 'Pago aprobado'

        # El cliente no acepta el total solicitado por la óptica.
        RECHAZADA = 'Rechazada', 'Rechazada'

    fecha_de_envio = models.DateTimeField(null=True, blank=True, default=None)
    orden_trabajo = models.OneToOneField(OrdenTrabajo, null=True, blank=True, on_delete=models.SET_NULL)
    armazon = models.ForeignKey(CatalogoArmazones, null=True, blank=True, on_delete=models.SET_NULL)
    tratamientos_cristal = models.ManyToManyField(TratamientoCristal, blank=True)
    precio_cristal = models.IntegerField(validators=[numero_no_negativo])
    vendedor = models.ForeignKey(
        Usuario,
        null=True, blank=True,
        on_delete=models.SET_NULL,
        validators=[usuario_gestion]
    )
    cantidad = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1)])
    monto_cubierto_convenio = models.IntegerField(validators=[numero_no_negativo])
    aceptada = models.BooleanField(default=False)
    firma = models.OneToOneField(Documento, null=True, blank=True, on_delete=models.SET_NULL)
    estado = models.CharField(max_length=30, choices=Estado.choices)
    solicitud_convenio = models.OneToOneField(SolicitudConvenio, null=True, blank=True, on_delete=models.SET_NULL)

    @property
    def subtotal(self):
        tratamientos_total = (
            sum(tc.precio for tc in self.tratamientos_cristal.all())
            if self.pk else 0
        )
        precio_unitario = (
            self.precio_cristal
            + (0 if self.armazon is None else self.armazon.precio)
            + tratamientos_total
        )
        return precio_unitario * self.cantidad

    @property
    def total(self):
        return max(0, self.subtotal - self.monto_cubierto_convenio)

    def __repr__(self):
        return f"{self._meta.label}({self.pk})"


class OrdenPostventa(HistorialEstadoMixin, models.Model):
    class Estado(models.TextChoices):
        SOLICITUD_RECIBIDA = 'Solicitud recibida', 'Solicitud recibida'
        GARANTIA_APROBADA = 'Garantía aprobada', 'Garantía aprobada'
        GARANTIA_RECHAZADA = 'Garantía rechazada', 'Garantía rechazada'
        LISTO_PARA_RETIRO = 'Listo para retiro', 'Listo para retiro'
        RETIRADO = 'Retirado', 'Retirado'

    numero_orden = models.BigIntegerField(unique=True, blank=False)
    estado = models.CharField(max_length=90, choices=Estado.choices)
    cliente = models.ForeignKey(Usuario, null=True, blank=True, on_delete=models.SET_NULL, validators=[usuario_cliente])
    producto = models.ForeignKey(OrdenTrabajo, null=True, blank=True, on_delete=models.SET_NULL)
    motivo = models.CharField(max_length=200)
    descripcion_desperfecto = models.CharField(max_length=800, null=True, blank=True)
    imagenes_producto = models.ManyToManyField(Documento, blank=True)
    accion_realizada = models.CharField(max_length=600, blank=True)
    laboratorio = models.CharField(max_length=150, null=True, blank=True)
    entrega = models.OneToOneField(
        Entrega,
        null=True, blank=True,
        on_delete=models.SET_NULL,
    )

    def __repr__(self):
        return f"{self._meta.label}({self.numero_orden})"


class EvaluacionPostventa(models.Model):
    orden_postventa = models.OneToOneField(
        OrdenPostventa,
        null=True, blank=True,
        on_delete=models.SET_NULL,
    )
    descripcion_falla = models.CharField(max_length=800)
    imagenes_producto = models.ManyToManyField(Documento, blank=True)
    evaluacion_taller = models.CharField(max_length=800)
    aplica_garantia = models.BooleanField()
    aplica_mal_uso = models.BooleanField()
    resultado_evaluacion = models.CharField(max_length=800)
    # Las evaluaciones anteriores a este campo quedan sin fecha
    fecha = models.DateTimeField(auto_now_add=True, null=True)
    evaluado_por = models.ForeignKey(
        Usuario,
        null=True, blank=True,
        on_delete=models.SET_NULL,
        validators=[usuario_gestion]
    )

    def __repr__(self):
        return f"{self._meta.label}(OPV: {self.orden_postventa})"