from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q
from .models import PeriodoNomina, ConceptoNomina, ReciboNomina, ConceptoRecibo
from .serializers import (
    PeriodoNominaSerializer, ConceptoNominaSerializer,
    ReciboNominaSerializer, ConceptoReciboSerializer
)


class PeriodoNominaViewSet(viewsets.ModelViewSet):
    queryset = PeriodoNomina.objects.select_related('creado_por').all()
    serializer_class = PeriodoNominaSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = PeriodoNomina.objects.select_related('creado_por').all()
        estado = self.request.query_params.get('estado', None)
        tipo = self.request.query_params.get('tipo', None)
        
        if estado:
            queryset = queryset.filter(estado=estado)
        if tipo:
            queryset = queryset.filter(tipo=tipo)
        
        return queryset

    def perform_create(self, serializer):
        serializer.save(creado_por=self.request.user)


class ConceptoNominaViewSet(viewsets.ModelViewSet):
    queryset = ConceptoNomina.objects.all()
    serializer_class = ConceptoNominaSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = ConceptoNomina.objects.all()
        tipo = self.request.query_params.get('tipo', None)
        activo = self.request.query_params.get('activo', None)
        
        if tipo:
            queryset = queryset.filter(tipo=tipo)
        if activo is not None:
            queryset = queryset.filter(activo=activo.lower() == 'true')
        
        return queryset


class ReciboNominaViewSet(viewsets.ModelViewSet):
    queryset = ReciboNomina.objects.select_related('periodo', 'empleado', 'creado_por').prefetch_related('conceptos').all()
    serializer_class = ReciboNominaSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = ReciboNomina.objects.select_related('periodo', 'empleado', 'creado_por').prefetch_related('conceptos').all()
        
        periodo_id = self.request.query_params.get('periodo', None)
        empleado_id = self.request.query_params.get('empleado', None)
        
        if periodo_id:
            queryset = queryset.filter(periodo_id=periodo_id)
        if empleado_id:
            queryset = queryset.filter(empleado_id=empleado_id)
        
        return queryset

    def perform_create(self, serializer):
        serializer.save(creado_por=self.request.user)

    @action(detail=False, methods=['get'])
    def por_empleado(self, request):
        """Obtiene todos los recibos de un empleado"""
        empleado_id = request.query_params.get('empleado_id')
        if not empleado_id:
            return Response({'error': 'empleado_id es requerido'}, status=status.HTTP_400_BAD_REQUEST)
        
        recibos = self.get_queryset().filter(empleado_id=empleado_id)
        serializer = self.get_serializer(recibos, many=True)
        return Response(serializer.data)


class ConceptoReciboViewSet(viewsets.ModelViewSet):
    queryset = ConceptoRecibo.objects.select_related('recibo', 'concepto').all()
    serializer_class = ConceptoReciboSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = ConceptoRecibo.objects.select_related('recibo', 'concepto').all()
        recibo_id = self.request.query_params.get('recibo', None)
        if recibo_id:
            queryset = queryset.filter(recibo_id=recibo_id)
        return queryset

