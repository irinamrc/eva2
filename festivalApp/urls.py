# En tu_proyecto/urls.py

from django.contrib import admin
from django.urls import path
# 1. Importa todas las vistas tradicionales (HTML)
from festivalApp import views 
# 2. Importa las funciones de vista REST (JSON)
from festivalApp.api_views import actuacion_list, actuacion_detail 

# --- autenticacion! ---
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView 
# ---------------------------


urlpatterns = [
    # Declaraciones duplicadas eliminadas:
    path('admin/', admin.site.urls),
    
    # -------------------------------------------------------------
    # RUTAS TRADICIONALES (HTML)
    # -------------------------------------------------------------
    path('', views.home, name='home'),
    path('programacion/', views.programacion, name='programacion'),
    path('actuaciones/', views.listado_actuacion, name='listado_actuacion'),
    path('agregarActuacion/', views.agregar_actuacion, name='agregar_actuacion'),
    path('editarActuacion/<int:id>/', views.editar_actuacion, name='editar_actuacion'),
    path('eliminarActuacion/<int:id>/', views.eliminar_actuacion, name='eliminar_actuacion'),
    
    # -------------------------------------------------------------
    # RUTAS DE LA API REST (JSON)
    # -------------------------------------------------------------
    # GET (Lista) y POST (Crear)
    path('api/actuaciones/', actuacion_list, name='actuacion-list'),
    
    # GET (Detalle), PUT (Actualizar) y DELETE (Eliminar)
    path('api/actuaciones/<int:pk>/', actuacion_detail, name='actuacion-detail'),

    # -------------------------------------------------------------
    # RUTAS DE LA API REST (JSON) - ENRUTAMIENTO CLARAMENTE DEFINIDO
    # -------------------------------------------------------------
    # GET (Lista) y POST (Crear)
    path('api/actuaciones/', actuacion_list, name='actuacion-list'),
    
    # GET (Detalle), PUT (Actualizar) y DELETE (Eliminar)
    path('api/actuaciones/<int:pk>/', actuacion_detail, name='actuacion-detail'),
    # -------------------------------------------------------------
    # RUTAS DE AUTENTICACIÓN JWT
    # -------------------------------------------------------------
    # Obtiene (POST) el token de acceso y refresh
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    # Refresca (POST) el token de acceso con el token de refresh
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),



]

# NOTA: Asegúrate de que no hay código comentado o en desuso flotando en el archivo.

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