
from rest_framework import serializers
# Asegúrate de importar tu modelo desde la ubicación correcta
from .models import Actuacion 


class ActuacionSerializer(serializers.ModelSerializer):
    """
    Serializador para el modelo Actuacion.
    Utiliza ModelSerializer para generar automáticamente campos
    basados en los campos del modelo.
    """
    
    # OPCIONAL: Puedes añadir un campo de solo lectura para el ID (pk)
    # id = serializers.IntegerField(read_only=True)

    class Meta:
        # Define el modelo a serializar
        model = Actuacion
        
        # Indica que se deben incluir TODOS los campos del modelo
        # Alternativamente, puedes usar fields = ('id', 'nombre_artista', 'fecha_presentacion', ...)
        fields = '__all__'
        
        # Opcional: Define campos de sólo lectura si no quieres que se puedan modificar
        # read_only_fields = ('id',)