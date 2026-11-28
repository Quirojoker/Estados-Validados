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
    
    nombre_metodologia=models.CharField(max_length=200)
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
    señal_ruido = models.CharField(max_length=50)
    relacion_pico_valle = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.nombre_metodologia} - {self.codigo_validacion} - {self.tipo_analisis}"
    
class ResultadosUsuarios(models.Model):
    
    #llave foranea que enlaza los resultados con una especificación
    especificacion=models.ForeignKey(Especificaciones, on_delete=models.CASCADE)

    fecha_analisis=models.DateField()
    lote=models.CharField(max_length=200)
    numero_registro=models.CharField(max_length=50, blank=True, null=True)
    columna_codigo=models.CharField(max_length=255)
    tiempo_retencion=models.FloatField()
    factor_capacidad=models.FloatField()
    platos_teoricos=models.IntegerField()
    asimetria=models.FloatField()
    resolucion=models.FloatField()
    precision=models.FloatField()
    señal_ruido=models.CharField(max_length=50)
    relacion_pico_valle=models.CharField(max_length=50)
    numero_secuencia=models.CharField(max_length=50)
    observaciones=models.TextField()
    cumple_especificaciones=models.BooleanField()
    diligenciado_por=models.CharField(max_length=255)
    revisado_por=models.CharField(max_length=255)

    def __str__(self):
        return f"{self.fecha_analisis} - {self.lote} - {self.numero_registro}-{self.especificacion.nombre_metodologia}-{self.especificacion.get_tipo_analisis_display()}"