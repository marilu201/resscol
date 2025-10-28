from django.shortcuts import render, redirect, get_object_or_404
from .forms import LoginForm, ApoderadoForm, ConductorForm
from .models import Location, Apoderado, Conductor
import folium

# ======================== PAGINAS PRINCIPALES ========================


def home(request):
    return render(request, 'furgonn/home.html')


def contactanos(request):
    return render(request, 'furgonn/contactanos.html')


def elegir_tipo_usuario(request):
    next_url = request.GET.get('next')
    if next_url == '/registrar_apoderado/':
        return redirect('registrar_apoderado')
    elif next_url == '/registrar_conductor/':
        return redirect('registrar_conductor')

    return render(request, 'furgonn/login_choice.html')


# ======================== AUTENTICACION ========================

def login_usuario(request, user_type):
    error = None

    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            if user_type == 'apoderado':
                try:
                    user = Apoderado.objects.get(
                        username=username, password=password)
                    request.session['apoderado_id'] = user.id
                    return redirect('lista_apoderados')
                except Apoderado.DoesNotExist:
                    error = "Credenciales incorrectas"

            elif user_type == 'conductor':
                try:
                    user = Conductor.objects.get(
                        username=username, password=password)
                    request.session['conductor_id'] = user.id
                    return redirect('maps')
                except Conductor.DoesNotExist:
                    error = "Credenciales incorrectas"
    else:
        form = LoginForm()

    return render(request, f'furgonn/login_{user_type}.html', {'form': form, 'error': error})


def login_apoderado(request):
    return login_usuario(request, 'apoderado')


def login_conductor(request):
    return login_usuario(request, 'conductor')


def logout_usuario(request):
    request.session.flush()
    return redirect('home')

# ======================== REGISTROS ========================


def registrar_apoderado(request):
    if request.method == 'POST':
        form = ApoderadoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ApoderadoForm()
    return render(request, 'furgonn/registrar_apoderado.html', {'form': form})


def registrar_conductor(request):
    if request.method == 'POST':
        form = ConductorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ConductorForm()
    return render(request, 'furgonn/registrar_conductor.html', {'form': form})

# ======================== FUNCIONALIDAD ========================


def maps(request):
    locations = Location.objects.all()
    if not locations.exists():
        return render(request, 'furgonn/maps.html', {'error': 'No hay ubicaciones disponibles'})

    initial_map = folium.Map(location=[-33.5897786, -70.583711], zoom_start=14)

    for location in locations:
        folium.Marker(
            [location.lat, location.lng],
            popup=f'Establecimiento: {location.name}',
            tooltip='Haz clic para más información'
        ).add_to(initial_map)

    context = {'maps': initial_map._repr_html_(), 'locations': locations}
    return render(request, 'furgonn/maps.html', context)

# ======================== VISTAS PROTEGIDAS ========================


def lista_apoderados(request):
    if 'apoderado_id' not in request.session and 'conductor_id' not in request.session:
        return redirect('elegir_tipo_usuario')
    apoderados = Apoderado.objects.all()
    return render(request, 'furgonn/lista_apoderados.html', {'apoderados': apoderados})


def apoderado_recorrido(request, apoderado_id):
    if 'apoderado_id' not in request.session and 'conductor_id' not in request.session:
        return redirect('elegir_tipo_usuario')
    apoderado = get_object_or_404(Apoderado, id=apoderado_id)
    return render(request, 'furgonn/apoderado_recorrido.html', {'apoderado': apoderado})
