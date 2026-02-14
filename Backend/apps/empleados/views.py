from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q
from .models import Departamento, Puesto, Empleado
from .serializers import (
    DepartamentoSerializer, PuestoSerializer, 
    EmpleadoSerializer, EmpleadoCreateSerializer
)


class DepartamentoViewSet(viewsets.ModelViewSet):
    queryset = Departamento.objects.all()
    serializer_class = DepartamentoSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Departamento.objects.all()
        activo = self.request.query_params.get('activo', None)
        if activo is not None:
            queryset = queryset.filter(activo=activo.lower() == 'true')
        return queryset


class PuestoViewSet(viewsets.ModelViewSet):
    queryset = Puesto.objects.select_related('departamento').all()
    serializer_class = PuestoSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Puesto.objects.select_related('departamento').all()
        departamento_id = self.request.query_params.get('departamento', None)
        activo = self.request.query_params.get('activo', None)
        
        if departamento_id:
            queryset = queryset.filter(departamento_id=departamento_id)
        if activo is not None:
            queryset = queryset.filter(activo=activo.lower() == 'true')
        return queryset


class EmpleadoViewSet(viewsets.ModelViewSet):
    queryset = Empleado.objects.select_related('puesto', 'puesto__departamento', 'usuario').all()
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.action == 'create':
            return EmpleadoCreateSerializer
        return EmpleadoSerializer

    def get_queryset(self):
        queryset = Empleado.objects.select_related('puesto', 'puesto__departamento', 'usuario').all()
        
        # Filtros
        estado = self.request.query_params.get('estado', None)
        puesto_id = self.request.query_params.get('puesto', None)
        departamento_id = self.request.query_params.get('departamento', None)
        activo = self.request.query_params.get('activo', None)
        search = self.request.query_params.get('search', None)
        
        if estado:
            queryset = queryset.filter(estado=estado)
        if puesto_id:
            queryset = queryset.filter(puesto_id=puesto_id)
        if departamento_id:
            queryset = queryset.filter(puesto__departamento_id=departamento_id)
        if activo is not None:
            queryset = queryset.filter(activo=activo.lower() == 'true')
        if search:
            queryset = queryset.filter(
                Q(numero_empleado__icontains=search) |
                Q(nombre__icontains=search) |
                Q(apellido_paterno__icontains=search) |
                Q(apellido_materno__icontains=search) |
                Q(email__icontains=search)
            )
        
        return queryset

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    @action(detail=False, methods=['get'])
    def activos(self, request):
        """Lista todos los empleados activos"""
        empleados = self.get_queryset().filter(estado='activo', activo=True)
        serializer = self.get_serializer(empleados, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def cambiar_estado(self, request, pk=None):
        """Cambia el estado de un empleado"""
        empleado = self.get_object()
        nuevo_estado = request.data.get('estado')
        
        if nuevo_estado not in dict(Empleado.ESTADO_CHOICES):
            return Response(
                {'error': 'Estado inválido'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        empleado.estado = nuevo_estado
        empleado.save()
        
        serializer = self.get_serializer(empleado)
        return Response(serializer.data)

