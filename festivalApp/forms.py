# festivalApp/forms.py

from django import forms
from festivalApp.models import Actuacion
from django.forms import TimeInput, DateInput, Select
from django.core.validators import RegexValidator 
from django.core.exceptions import ValidationError

# Validador para SOLO LETRAS (Permite mayúsculas, minúsculas y espacios)
solo_letras_validator = RegexValidator(
    regex=r'^[a-zA-Z\s]+$',
    message='Este campo solo puede contener letras y espacios.',
    code='solo_letras'
)

class FormActuacion(forms.ModelForm):
    # ----------------------------------------------------
    # 1. SOBRESCRIBIR CAMPO: Definimos ambos como CharField temporales
    # ----------------------------------------------------
    nombre_artista = forms.CharField(required=False)
    
    # ¡CORRECCIÓN 1: El campo 'escenario' también debe ser CharField temporal!
    escenario = forms.CharField(required=False) 
    
    class Meta:
        model = Actuacion
        fields = '__all__'
        widgets = {
             'fecha_presentacion': DateInput(format='%d-%m-%Y', attrs={'type': 'date'}),
             'hora_inicio': TimeInput(format='%H:%M'), 
             'hora_termino': TimeInput(format='%H:%M'),
        }

    # ¡CORRECCIÓN 2: El constructor acepta el nuevo parámetro!
    def __init__(self, *args, artistas_choices=None, escenarios_choices=None, **kwargs):
        super().__init__(*args, **kwargs)
        
        # --- Lógica para nombre_artista (Se mantiene igual) ---
        if artistas_choices:
            choices = [ (a, a) for a in artistas_choices ]
            self.fields['nombre_artista'] = forms.ChoiceField(
                choices=choices,
                required=True,
                label='Nombre del Artista o Banda',
                widget=forms.Select(attrs={'class': 'form-control'})
            )
        else:
            self.fields['nombre_artista'] = forms.CharField(
                validators=[solo_letras_validator],
                widget=forms.TextInput(attrs={'class': 'form-control', 'title': 'Solo letras y espacios'}),
                label='Nombre del Artista o Banda'
            )
            
        # --- ¡CORRECCIÓN 3: Nueva lógica para Escenario! ---
        if escenarios_choices:
            # Creamos una lista de tuplas para el ChoiceField: [('valor_bd', 'Etiqueta')]
            choices = [ (e, e) for e in escenarios_choices ]
            self.fields['escenario'] = forms.ChoiceField(
                choices=choices,
                required=True,
                label='Escenario / Lugar',
                widget=forms.Select(attrs={'class': 'form-control'})
            )
        else:
            # Opción de fallback si no hay opciones dinámicas
            self.fields['escenario'] = forms.CharField(
                validators=[solo_letras_validator],
                widget=forms.TextInput(attrs={'class': 'form-control', 'title': 'Solo letras y espacios'}),
                label='Escenario / Lugar'
            )
            
        # 3. Aplicar clase 'form-control' al resto de campos (si no usas widget_tweaks)
        for field_name in ['fecha_presentacion', 'hora_inicio', 'hora_termino']:
            self.fields[field_name].widget.attrs['class'] = 'form-control'


    # ----------------------------------------------------
    # 4. VALIDACIÓN LÓGICA (Hora Inicio < Hora Término)
    # ----------------------------------------------------
    def clean(self):
        cleaned_data = super().clean()
        
        hora_inicio = cleaned_data.get('hora_inicio')
        hora_termino = cleaned_data.get('hora_termino')
        
        if hora_inicio and hora_termino:
            if hora_termino <= hora_inicio:
                self.add_error('hora_inicio', "La hora de inicio debe ser anterior a la hora de término.")
                self.add_error('hora_termino', "La hora de término debe ser posterior a la hora de inicio.")
            
        return cleaned_data
