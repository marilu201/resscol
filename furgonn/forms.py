
from django import forms
from django.core.exceptions import ValidationError
from django.shortcuts import render
import folium
from .models import Conductor, Apoderado, Location
import re


# Formulario para Conductor
from django import forms
from .models import Apoderado

class ApoderadoForm(forms.ModelForm):
    class Meta:
        model = Apoderado
        fields = [
            'username', 'nombre', 'rut', 'telefono', 'direccion', 'nombre_alumno',
            'rut_alumno', 'colegio', 'hora_entrada', 'whatsapp', 'password'
        ]
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'rut': forms.TextInput(attrs={'class': 'form-control'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
            'direccion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'nombre_alumno': forms.TextInput(attrs={'class': 'form-control'}),
            'rut_alumno': forms.TextInput(attrs={'class': 'form-control'}),
            'colegio': forms.Select(attrs={'class': 'form-control'}),
            'hora_entrada': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'whatsapp': forms.TextInput(attrs={'class': 'form-control'}),
            'password': forms.PasswordInput(attrs={'class': 'form-control'}),
        }


    # Añadir validación para el username
    def clean_username(self):
        username = self.cleaned_data.get('username')
        # Verificar si el nombre de usuario ya existe
        if Apoderado.objects.filter(username=username).exists():
            raise ValidationError("Este nombre de usuario ya está en uso.")
        return username


    # Validaciones personalizadas
    def clean_rut(self):
        rut = self.cleaned_data.get('rut')
        if not re.match(r'^\d{1,2}\.\d{3}\.\d{3}-[\dkK]$', rut):
            raise ValidationError("El RUT no tiene un formato válido. Ejemplo: 12.345.678-9")
        return rut

    def clean_patente(self):
        patente = self.cleaned_data.get('patente')
        if len(patente) < 6:
            raise ValidationError("La patente debe tener al menos 6 caracteres.")
        return patente

    def clean_telefono(self):
        telefono = self.cleaned_data.get('telefono')
        if not telefono.isdigit() or len(telefono) < 9:
            raise ValidationError("El número de teléfono debe tener al menos 9 dígitos y ser numérico.")
        return telefono


# Formulario para Apoderado
class ConductorForm(forms.ModelForm):
    class Meta:
        model = Conductor
        fields = ['username', 'nombre', 'rut', 'telefono', 'direccion', 'patente', 'colegio', 'password']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
            'direccion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'patente': forms.TextInput(attrs={'class': 'form-control'}),
            'colegio': forms.Select(attrs={'class': 'form-control'}),
            'password': forms.PasswordInput(attrs={'class': 'form-control'}),
        }


    # Añadir validación para el username
    def clean_username(self):
        username = self.cleaned_data.get('username')
        # Verificar si el nombre de usuario ya existe
        if Conductor.objects.filter(username=username).exists():
            raise ValidationError("Este nombre de usuario ya está en uso.")
        return username

        
    def clean_rut(self):
        rut = self.cleaned_data.get('rut')
        if not re.match(r'^\d{1,2}\.\d{3}\.\d{3}-[\dkK]$', rut):
            raise ValidationError("El RUT no tiene un formato válido. Ejemplo: 12.345.678-9")
        return rut

    def clean_whatsapp(self):
        whatsapp = self.cleaned_data.get('whatsapp')
        if not whatsapp.isdigit() or len(whatsapp) < 9:
            raise ValidationError("El número de WhatsApp debe tener al menos 9 dígitos y ser numérico.")
        return whatsapp



class LoginForm(forms.Form):
    username = forms.CharField(max_length=100, label="Usuario", widget=forms.TextInput(attrs={'class': 'form-control'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control'}), label="Contraseña")

def maps(request):
    locations = Location.objects.all()
    initial_map = folium.Map(location=[-33.5897786, -70.583711], zoom_start=14)

    for location in locations:
        folium.Marker(
            [location.lat, location.lng],
            popup=f'Establecimiento: {location.name}',
            tooltip='Haz clic para más información'
        ).add_to(initial_map)

    context = {'maps': initial_map._repr_html_(), 'locations': locations}
    return render(request, 'furgonn/maps.html', context)