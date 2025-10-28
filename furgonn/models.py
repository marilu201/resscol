



from django.db import models

# Modelo para Apoderado


# Modelo para Conductor
from django.db import models

# Modelo para Apoderado
class Apoderado(models.Model):
    username = models.CharField(max_length=100, unique=True)  # Campo username
    nombre = models.CharField(max_length=100)
    rut = models.CharField(max_length=20, unique=True)
    telefono = models.CharField(max_length=15)
    direccion = models.CharField(max_length=200)
    nombre_alumno = models.CharField(max_length=100)
    rut_alumno = models.CharField(max_length=20)
    
    # Lista de colegios
    COLEGIOS = [
        ('Colegio Las Nieves', 'Colegio Las Nieves'),
        ('Colegio Acropolis', 'Colegio Acropolis'),
        ('Colegio Los Olmos', 'Colegio Los Olmos'),
    ]
    colegio = models.CharField(max_length=100, choices=COLEGIOS)
    hora_entrada = models.TimeField()
    whatsapp = models.CharField(max_length=15, default="sin_whatsapp")
    password = models.CharField(max_length=255, default='defaultpassword')

    def __str__(self):
        return f"{self.nombre} - {self.nombre_alumno}"



# Modelo para Conductor
class Conductor(models.Model):
    username = models.CharField(max_length=100, unique=True)  # Campo username
    nombre = models.CharField(max_length=100)
    rut = models.CharField(max_length=20, unique=True)
    telefono = models.CharField(max_length=15)
    direccion = models.CharField(max_length=200)
    patente = models.CharField(max_length=10, unique=True)

    # Lista de colegios
    COLEGIOS = [
        ('Colegio Las Nieves', 'Colegio Las Nieves'),
        ('Colegio Acropolis', 'Colegio Acropolis'),
        ('Colegio Los Olmos', 'Colegio Los Olmos'),
    ]
    colegio = models.CharField(max_length=100, choices=COLEGIOS)
    password = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.nombre} - {self.patente}"


# Modelo para ubicaciones (Establecimientos)
class Location(models.Model):
    name = models.CharField(max_length=250, verbose_name='Establecimiento')
    address = models.CharField(max_length=250, verbose_name='Dirección')
    lat = models.FloatField(verbose_name='Latitud')
    lng = models.FloatField(verbose_name='Longitud')

    class Meta:
        verbose_name = 'Establecimiento'
        verbose_name_plural = 'Establecimientos'
        ordering = ['name']

    def __str__(self):
        return self.name
