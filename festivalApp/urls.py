from django.contrib import admin
from django.urls import path
from festivalApp import views  # Importamos las vistas desde la app

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('programacion/', views.programacion, name='programacion'),
    path('actuaciones/', views.listado_actuacion, name='listado_actuacion'),
    path('agregarActuacion/', views.agregar_actuacion, name='agregar_actuacion'),
    #path('agregarProyecto/', views.agregar_proyecto, name='agregar_proyecto'),
    path('editarActuacion/<int:id>/', views.editar_actuacion, name='editar_actuacion'),
    path('eliminarActuacion/<int:id>/', views.eliminar_actuacion, name='eliminar_actuacion'),
]

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('', views.home, name='home'),
#     path('programacion/', views.programacion, name='programacion'),
    
#     RUTAS CRUD (Ahora Actuaciones en lugar de Proyectos)
    
#     READ: Lista todas las actuaciones
#     path('actuaciones/', views.listado_actuaciones, name='listado_actuaciones'),
    
#     CREATE: Agrega una nueva actuación
#     path('agregarActuacion/', views.agregar_actuacion, name='agregar_actuacion'),
    
#     UPDATE: Edita una actuación específica
#     path('editarActuacion/<int:id>/', views.editar_actuacion, name='editar_actuacion'),
    
#     DELETE: Elimina una actuación específica
#     path('eliminarActuacion/<int:id>/', views.eliminar_actuacion, name='eliminar_actuacion'),
# ]