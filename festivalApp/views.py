from django.shortcuts import render, redirect, get_object_or_404
from datetime import datetime
import requests

# from festivalApp.models import Proyecto
# from festivalApp.forms import FormProyecto
from festivalApp.models import Actuacion  # Asumiendo que usas Actuacion ahora
from festivalApp.forms import FormActuacion # Asumiendo que usas FormActuacion ahora
from django.contrib import messages



# ----- INFO FESTIVAL -----
festival_info = {
    'nombre': "Festival Solar Primavera 2025",
    'fechas': "08 Septiembre - 12 Octubre 2025",
    'lugar': "Parque Central, Ciudad de la Música",
    'descripcion': " la experiencia única del <strong>Festival Solar Primavera 2025</strong>, un evento de tres días que reúne a los "
                   "mejores artistas nacionales e internacionales en un entorno lleno de música, naturaleza y cultura. "
                   "Prepárate para disfrutar de una celebración vibrante en el corazón de la Ciudad de la Música."
}

programacion_data = {
    '08 Septiembre': [
        {'hora_inicio': '11:00', 'hora_fin': '19:00', 'artista': 'Los Funkitos', 'escenario': 'Sol', 'principal': False},
        {'hora_inicio': '20:00', 'hora_fin': '21:30', 'artista': 'Lunares', 'escenario': 'Luna', 'principal': True},
    ],
    '11 Octubre': [
        {'hora_inicio': '17:00', 'hora_fin': '18:30', 'artista': 'Electro Zen', 'escenario': 'Sol', 'principal': False},
        {'hora_inicio': '19:00', 'hora_fin': '21:00', 'artista': 'Rockmánticos', 'escenario': 'Luna', 'principal': True},
    ],
    '12 Octubre': [
        {'hora_inicio': '16:30', 'hora_fin': '17:30', 'artista': 'Acústico Sur', 'escenario': 'Sol', 'principal': False},
        {'hora_inicio': '18:00', 'hora_fin': '20:00', 'artista': 'Estrella Final', 'escenario': 'Luna', 'principal': True},
    ],
}

def get_countdown():
    festival_start = datetime(2025, 9, 8, 11, 0)
    now = datetime.now()
    delta = festival_start - now
    return str(delta).split('.')[0] if delta.total_seconds() > 0 else "🎉 ¡El festival está en curso ahora!"

def home(request):
    context = {
        'festival': festival_info,
        'countdown': get_countdown()
    }
    return render(request, 'festivalApp/home.html', context)

def programacion(request):
    now = datetime.now().time()
    programacion_con_estado = {}

    for dia, shows in programacion_data.items():
        programacion_con_estado[dia] = []
        for show in shows:
            inicio = datetime.strptime(show['hora_inicio'], '%H:%M').time()
            fin = datetime.strptime(show['hora_fin'], '%H:%M').time()
            show_copy = show.copy()
            show_copy['en_curso'] = inicio <= now <= fin
            programacion_con_estado[dia].append(show_copy)

    context = {
        'programacion': programacion_con_estado,
        'hora_actual': now,
        'clima': obtener_pronostico_clima()
    }
    return render(request, 'festivalApp/programacion.html', context)

def obtener_pronostico_clima(ciudad='santiago de chile'):
    API_KEY = '2b3f2c1cc6ace95ed2bdc7224865c05a'
    URL = f'https://api.openweathermap.org/data/2.5/forecast?q={ciudad}&appid={API_KEY}&units=metric&lang=es'
    try:
        respuesta = requests.get(URL)
        if respuesta.status_code == 200:
            datos = respuesta.json()
            return [{
                'fecha': clima['dt_txt'],
                'descripcion': clima['weather'][0]['description'],
                'temperatura': clima['main']['temp']
            } for clima in datos['list'][:4]]
    except:
        pass
    return None

# ----- CRUD ACTUACIONES -----
# ----- CONSULTAR -----
def listado_actuacion(request):
    actuacion = Actuacion.objects.all()
    return render(request, 'festivalApp/actuaciones.html', {'actuacion': actuacion})




def eliminar_actuacion(request, id):
    actuacion = get_object_or_404(Actuacion, id=id)
    
    # Guardamos el nombre antes de borrar, ya que después no podremos acceder a él
    nombre_borrado = actuacion.nombre_artista 
    
    if request.method == 'POST':
        actuacion.delete()
        
        # AÑADIDO: Mensaje de confirmación de borrado
        messages.success(request, f"🗑️ ¡La actuación de '{nombre_borrado}' ha sido eliminada permanentemente!")
        
        return redirect('listado_actuacion')
    
    # Si es GET, se muestra la página de confirmación
    return render(request, 'festivalApp/eliminar.html', {'actuacion': actuacion})


# festivalApp/views.py

# ... (código anterior) ...

# Función de ayuda para extraer listas únicas de artistas y escenarios (RENOMBRADA Y CORREGIDA)
def get_festival_choices():
    artistas = set()
    escenarios = set()
    for shows in programacion_data.values():
        for show in shows:
            artistas.add(show['artista'])
            escenarios.add(show['escenario'])
            
    # Devolvemos una tupla con ambos sets como listas ordenadas
    return sorted(list(artistas)), sorted(list(escenarios))


# ----- AGREGAR -----
# festivalApp/views.py

# ... (código anterior) ...

# ----- AGREGAR -----
# ----- AGREGAR -----
def agregar_actuacion(request): # <-- Renombrada para mayor claridad
    artistas_disponibles, escenarios_disponibles = get_festival_choices() # 1. Obtenemos la lista de artistas y escenarios
    
    # 2. Instanciamos el formulario, pasándole la lista
    form = FormActuacion(artistas_choices=artistas_disponibles, escenarios_choices=escenarios_disponibles)
    
    if request.method == 'POST':
        # 3. Instanciamos el formulario con los datos POST y las opciones
        form = FormActuacion(request.POST, artistas_choices=artistas_disponibles, 
        escenarios_choices=escenarios_disponibles)

        
        if form.is_valid():
            form.save()
            nombre_creado = form.instance.nombre_artista 
            messages.success(request, f"🎉 ¡La actuación de '{nombre_creado}' ha sido registrada con éxito!")
            return redirect('listado_actuacion') 
        
        else:
            messages.error(request, "⚠️ Error al guardar el registro. Por favor, revisa las horas y fechas ingresadas.")
            
    return render(request, 'festivalApp/agregar.html', {'form': form})


# ----- ACTUALIZAR -----
def editar_actuacion(request, id):
    proyecto = get_object_or_404(Actuacion, id=id)
    # 1. Obtenemos AMBAS listas de opciones
    artistas_disponibles, escenarios_disponibles = get_festival_choices() 
    
    # 2. Instanciamos el formulario, pasando la instancia y AMBAS listas (¡CORRECCIÓN!)
    form = FormActuacion(
        instance=proyecto, 
        artistas_choices=artistas_disponibles,
        escenarios_choices=escenarios_disponibles
    )
    
    if request.method == 'POST':
        # 3. Instanciamos con los datos POST, la instancia y AMBAS opciones (¡CORRECCIÓN!)
        form = FormActuacion(
            request.POST, 
            instance=proyecto, 
            artistas_choices=artistas_disponibles,
            escenarios_choices=escenarios_disponibles
        )
        if form.is_valid():
            # ... (el resto de la lógica sigue igual) ...
            form.save()
            nombre_artista = form.cleaned_data.get('nombre_artista')
            messages.success(request, f"✅ Actuación de '{nombre_artista}' actualizada con éxito.")
            return redirect('listado_actuacion')
        else:
            messages.error(request, "⚠️ Error al actualizar el registro.")

    return render(request, 'festivalApp/ediitar.html', {'form': form})