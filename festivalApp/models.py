from django.db import models




class Actuacion(models.Model):
    # Campos que describen la presentación
    nombre_artista = models.CharField( # Se usa snake_case: nombre_artista
        max_length=100, 
        verbose_name="Nombre del Artista o Banda"
    )
    
    # Campo de Fecha
    fecha_presentacion = models.DateField( # Se usa snake_case: fecha_presentacion
        verbose_name="Fecha de la Presentación"
    )
    
    escenario = models.CharField( # Se usa snake_case: escenario
        max_length=50, 
        verbose_name="Escenario / Lugar"
    )
    
    # Campos de Hora (CORREGIDOS: Usan TimeField)
    hora_inicio = models.TimeField( # CORREGIDO
        verbose_name="Hora de Inicio"
    )
    
    hora_termino = models.TimeField( # CORREGIDO
        verbose_name="Hora de Término Estimada"
    )
    
    # Opcional: Campo para destacar en la web
    es_principal = models.BooleanField(
        default=False,
        verbose_name="¿Es Artista Principal (Headliner)?"
    )

    class Meta:
        verbose_name = "Actuación del Festival"
        verbose_name_plural = "Actuaciones del Festival"
        # Ordenar por fecha y luego por hora de inicio
        ordering = ['fecha_presentacion', 'hora_inicio'] 

    def __str__(self):
        return f"{self.nombre_artista} en {self.escenario} el {self.fecha_presentacion}"