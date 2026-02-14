from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ClienteViewSet, PedidoViewSet, ItemPedidoViewSet

router = DefaultRouter()
router.register(r'clientes', ClienteViewSet, basename='cliente')
router.register(r'', PedidoViewSet, basename='pedido')
router.register(r'items', ItemPedidoViewSet, basename='item-pedido')

urlpatterns = [
    path('', include(router.urls)),
]

