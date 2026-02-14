from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q
from .models import OrdenProduccion, AsignacionProduccion, RegistroProduccion
from .serializers import (
    OrdenProduccionSerializer, AsignacionProduccionSerializer, 
    RegistroProduccionSerializer
)


class OrdenProduccionViewSet(viewsets.ModelViewSet):
    queryset = OrdenProduccion.objects.select_related('pedido', 'supervisor', 'creado_por').all()
    serializer_class = OrdenProduccionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = OrdenProduccion.objects.select_related('pedido', 'supervisor', 'creado_por').all()
        
        estado = self.request.query_params.get('estado', None)
        pedido_id = self.request.query_params.get('pedido', None)
        fecha_desde = self.request.query_params.get('fecha_desde', None)
        fecha_hasta = self.request.query_params.get('fecha_hasta', None)
        search = self.request.query_params.get('search', None)
        
        if estado:
            queryset = queryset.filter(estado=estado)
        if pedido_id:
            queryset = queryset.filter(pedido_id=pedido_id)
        if fecha_desde:
            queryset = queryset.filter(fecha_inicio__gte=fecha_desde)
        if fecha_hasta:
            queryset = queryset.filter(fecha_inicio__lte=fecha_hasta)
        if search:
            queryset = queryset.filter(
                Q(numero_orden__icontains=search) |
                Q(pedido__numero_pedido__icontains=search)
            )
        
        return queryset

    def perform_create(self, serializer):
        serializer.save(creado_por=self.request.user)

    @action(detail=True, methods=['post'])
    def cambiar_estado(self, request, pk=None):
        """Cambia el estado de una orden de producción"""
        orden = self.get_object()
        nuevo_estado = request.data.get('estado')
        
        if nuevo_estado not in dict(OrdenProduccion.ESTADO_CHOICES):
            return Response(
                {'error': 'Estado inválido'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        orden.estado = nuevo_estado
        if nuevo_estado == 'completada' and not orden.fecha_fin_real:
            from django.utils import timezone
            orden.fecha_fin_real = timezone.now().date()
        orden.save()
        
        serializer = self.get_serializer(orden)
        return Response(serializer.data)


class AsignacionProduccionViewSet(viewsets.ModelViewSet):
    queryset = AsignacionProduccion.objects.select_related('orden', 'empleado').all()
    serializer_class = AsignacionProduccionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = AsignacionProduccion.objects.select_related('orden', 'empleado').all()
        orden_id = self.request.query_params.get('orden', None)
        empleado_id = self.request.query_params.get('empleado', None)
        
        if orden_id:
            queryset = queryset.filter(orden_id=orden_id)
        if empleado_id:
            queryset = queryset.filter(empleado_id=empleado_id)
        
        return queryset


class RegistroProduccionViewSet(viewsets.ModelViewSet):
    queryset = RegistroProduccion.objects.select_related('orden', 'empleado', 'registrado_por').all()
    serializer_class = RegistroProduccionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = RegistroProduccion.objects.select_related('orden', 'empleado', 'registrado_por').all()
        
        orden_id = self.request.query_params.get('orden', None)
        empleado_id = self.request.query_params.get('empleado', None)
        fecha = self.request.query_params.get('fecha', None)
        fecha_desde = self.request.query_params.get('fecha_desde', None)
        fecha_hasta = self.request.query_params.get('fecha_hasta', None)
        
        if orden_id:
            queryset = queryset.filter(orden_id=orden_id)
        if empleado_id:
            queryset = queryset.filter(empleado_id=empleado_id)
        if fecha:
            queryset = queryset.filter(fecha=fecha)
        if fecha_desde:
            queryset = queryset.filter(fecha__gte=fecha_desde)
        if fecha_hasta:
            queryset = queryset.filter(fecha__lte=fecha_hasta)
        
        return queryset.order_by('-fecha', '-created_at')

    def perform_create(self, serializer):
        serializer.save(registrado_por=self.request.user)

