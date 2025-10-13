# En festivalApp/api_views.py (SOLO VISTAS REST)

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .serializers import ActuacionSerializer
from .models import Actuacion

from django.shortcuts import get_object_or_404

# 1. VISTA PARA LISTAR Y CREAR (GET y POST)
@api_view(['GET', 'POST'])
def actuacion_list(request):
    # ... (código que ya tenías) ...
    # (El código que maneja GET y POST)
    if request.method == 'GET':
        actuaciones = Actuacion.objects.all()
        serializer = ActuacionSerializer(actuaciones, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = ActuacionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# 2. VISTA PARA DETALLE, ACTUALIZAR Y ELIMINAR (GET, PUT, DELETE)
@api_view(['GET', 'PUT', 'DELETE'])
def actuacion_detail(request, pk):
    try:
        actuacion = Actuacion.objects.get(pk=pk)
    except Actuacion.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    # ... (código que ya tenías) ...
    # (El código que maneja GET, PUT y DELETE)
    if request.method == 'GET':
        serializer = ActuacionSerializer(actuacion)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = ActuacionSerializer(actuacion, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        actuacion.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)