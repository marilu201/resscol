from django.urls import path
from . import views

urlpatterns = [
    # Página principal
    path('', views.home, name='home'),

    # Selección de tipo de usuario (redirección al registro o login correspondiente)
    path('elegir-tipo-usuario/', views.elegir_tipo_usuario,
         name='elegir_tipo_usuario'),

    # Login general y específico por tipo de usuario
    path('login/<str:user_type>/', views.login_usuario,
         name='login_usuario'),  # Login dinámico
    path('login/apoderado/', views.login_apoderado,
         name='login_apoderado'),    # Login apoderado
    path('login/conductor/', views.login_conductor,
         name='login_conductor'),    # Login conductor

    # Registro de usuarios
    path('registrar-apoderado/', views.registrar_apoderado,
         name='registrar_apoderado'),
    path('registrar-conductor/', views.registrar_conductor,
         name='registrar_conductor'),

    # Página de contacto
    path('contactanos/', views.contactanos, name='contactanos'),

    # Mapa interactivo
    path('maps/', views.maps, name='maps'),

    # Ruta para la lista de apoderados
    path('lista_apoderados/', views.lista_apoderados, name='lista_apoderados'),

    # Ruta para ver el recorrido de un apoderado
    path('apoderado_recorrido/<int:apoderado_id>/',
         views.apoderado_recorrido, name='apoderado_recorrido'),

    path('logout/', views.logout_usuario, name='logout_usuario'),

]

# # Ruta de login (asegúrate de usar la ruta que corresponda en tu proyecto)
# path('login/', views.login, name='login'),

# path('recorrido/', views.recorrido_conductor, name='recorrido_conductor'),
# path('iniciar-viaje/', views.iniciar_viaje, name='iniciar_viaje'),
