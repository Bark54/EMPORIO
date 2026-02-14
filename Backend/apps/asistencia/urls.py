from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TurnoViewSet, RegistroAsistenciaViewSet, JustificacionViewSet

router = DefaultRouter()
router.register(r'turnos', TurnoViewSet, basename='turno')
router.register(r'registros', RegistroAsistenciaViewSet, basename='registro-asistencia')
router.register(r'justificaciones', JustificacionViewSet, basename='justificacion')

urlpatterns = [
    path('', include(router.urls)),
]

