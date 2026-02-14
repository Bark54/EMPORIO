from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import OrdenProduccionViewSet, AsignacionProduccionViewSet, RegistroProduccionViewSet

router = DefaultRouter()
router.register(r'ordenes', OrdenProduccionViewSet, basename='orden-produccion')
router.register(r'asignaciones', AsignacionProduccionViewSet, basename='asignacion-produccion')
router.register(r'registros', RegistroProduccionViewSet, basename='registro-produccion')

urlpatterns = [
    path('', include(router.urls)),
]

