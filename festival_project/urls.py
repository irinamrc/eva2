"""
URL configuration for festival_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include #include() es una función de Django que permite conectar las rutas (URLs) definidas 
#en un archivo de una app con el archivo urls.py principal del proyecto.

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('festivalApp.urls')),
]


#SE PODIA asi de igual forma,pero hice la urls en la app festivalApp
# from django.contrib import admin
# from django.urls import path
# from festivalApp import views

# urlpatterns = [
#     path('', views.home),
#     path('programacion/', views.programacion),
# ]