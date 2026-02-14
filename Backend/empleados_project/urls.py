"""
URL configuration for empleados_project project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/empleados/', include('apps.empleados.urls')),
    path('api/asistencia/', include('apps.asistencia.urls')),
    path('api/pedidos/', include('apps.pedidos.urls')),
    path('api/produccion/', include('apps.produccion.urls')),
    path('api/nomina/', include('apps.nomina.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

