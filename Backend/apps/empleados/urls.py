from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DepartamentoViewSet, PuestoViewSet, EmpleadoViewSet

router = DefaultRouter()
router.register(r'departamentos', DepartamentoViewSet, basename='departamento')
router.register(r'puestos', PuestoViewSet, basename='puesto')
router.register(r'', EmpleadoViewSet, basename='empleado')

urlpatterns = [
    path('', include(router.urls)),
]

