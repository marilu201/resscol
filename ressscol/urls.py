from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin  
from django.urls import path, include  

urlpatterns = [
    path('admin/', admin.site.urls),  # Ruta para el panel de administración
    path('', include('furgonn.urls')),  # Incluye las rutas de la aplicación 'furgonn'
   
] 

# Si necesitas servir archivos multimedia (imágenes, documentos subidos por los usuarios), mantenlo
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


