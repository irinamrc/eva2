from django.contrib import admin
from festivalApp.models import Actuacion

# 1. Definir la clase ActuacionAdmin con la personalización
class ActuacionAdmin(admin.ModelAdmin):
    # Campos que se mostrarán en la lista del administrador
    list_display = ['nombre_artista', 'fecha_presentacion', 'escenario', 'hora_inicio', 'hora_termino', 'es_principal']

# 2. Registrar el modelo, pasando la clase de personalización
# Se elimina el primer admin.site.register(Actuacion)
admin.site.register(Actuacion, ActuacionAdmin)

# Nota: El comentario "# Register your models here." es opcional.

# from django.contrib import admin
# from festivalApp.models import Actuacion
# # Register your models here.

# admin.site.register(Actuacion)



# class ActuacionAdmin(admin.ModelAdmin):
#     list_display = ['nombre_artista', 'fecha_presentacion', 'escenario', 'hora_inicio', 'hora_termino', 'es_principal']

# # Register your models here.
# admin.site.register(Actuacion, ActuacionAdmin)

