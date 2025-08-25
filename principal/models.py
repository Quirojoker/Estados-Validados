from django.db import models

class Especificaciones(models.Model):
    ANALISIS_CHOICES=(
        ('VALORACIÓN', 'Valoración'),
        ('DISOLUCIÓN', 'Disolución'),
        ('IMPUREZAS', 'Impurezas'),
    )
    CUANTIFICACIONES_CHOICES=(
        ('HPLC', 'HPLC'),
        ('UPLC', 'UPLC'),
    )
    nombre_producto=models.CharField(max_length=200)
    metodologia=models.CharField(max_length=200)
    codigo_tecnica=models.CharField(max_length=50)
    codigo_validacion=models.CharField(max_length=100)
    tipo_analisis=models.CharField(max_length=50, choices=ANALISIS_CHOICES)
    principio_activo=models.CharField(max_length=100)
    metodo_cuantificacion=models.CharField(max_length=50, choices=CUANTIFICACIONES_CHOICES)
    fecha_validacion=models.DateField()
    tiempo_de_retencion=models.CharField(max_length=50)
    factor_de_capacidad = models.CharField(max_length=50)
    platos_teoricos = models.CharField(max_length=50)
    asimetria = models.CharField(max_length=50)
    resolucion = models.CharField(max_length=50)
    precision_del_sistema = models.CharField(max_length=50)
    senial_ruido = models.CharField(max_length=50)
    relacion_pico_valle = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.nombre_producto} - {self.codigo_validacion}"

    



