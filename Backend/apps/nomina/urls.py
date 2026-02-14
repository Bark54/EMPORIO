from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    PeriodoNominaViewSet, ConceptoNominaViewSet,
    ReciboNominaViewSet, ConceptoReciboViewSet
)

router = DefaultRouter()
router.register(r'periodos', PeriodoNominaViewSet, basename='periodo-nomina')
router.register(r'conceptos', ConceptoNominaViewSet, basename='concepto-nomina')
router.register(r'recibos', ReciboNominaViewSet, basename='recibo-nomina')
router.register(r'conceptos-recibo', ConceptoReciboViewSet, basename='concepto-recibo')

urlpatterns = [
    path('', include(router.urls)),
]

