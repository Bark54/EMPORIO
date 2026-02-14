from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q
from django.utils import timezone
from datetime import date, datetime
from .models import Turno, RegistroAsistencia, Justificacion
from .serializers import TurnoSerializer, RegistroAsistenciaSerializer, JustificacionSerializer


class TurnoViewSet(viewsets.ModelViewSet):
    queryset = Turno.objects.all()
    serializer_class = TurnoSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Turno.objects.all()
        activo = self.request.query_params.get('activo', None)
        if activo is not None:
            queryset = queryset.filter(activo=activo.lower() == 'true')
        return queryset


class RegistroAsistenciaViewSet(viewsets.ModelViewSet):
    queryset = RegistroAsistencia.objects.select_related('empleado', 'turno', 'registrado_por').all()
    serializer_class = RegistroAsistenciaSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = RegistroAsistencia.objects.select_related('empleado', 'turno', 'registrado_por').all()
        
        # Filtros
        empleado_id = self.request.query_params.get('empleado', None)
        fecha = self.request.query_params.get('fecha', None)
        fecha_desde = self.request.query_params.get('fecha_desde', None)
        fecha_hasta = self.request.query_params.get('fecha_hasta', None)
        tipo = self.request.query_params.get('tipo', None)
        estado = self.request.query_params.get('estado', None)
        
        if empleado_id:
            queryset = queryset.filter(empleado_id=empleado_id)
        if fecha:
            queryset = queryset.filter(fecha=fecha)
        if fecha_desde:
            queryset = queryset.filter(fecha__gte=fecha_desde)
        if fecha_hasta:
            queryset = queryset.filter(fecha__lte=fecha_hasta)
        if tipo:
            queryset = queryset.filter(tipo=tipo)
        if estado:
            queryset = queryset.filter(estado=estado)
        
        return queryset.order_by('-fecha', '-hora')

    def perform_create(self, serializer):
        serializer.save(registrado_por=self.request.user, es_manual=True)

    @action(detail=False, methods=['post'])
    def registrar_entrada(self, request):
        """Registra una entrada manual"""
        empleado_id = request.data.get('empleado_id')
        fecha = request.data.get('fecha', date.today().isoformat())
        hora = request.data.get('hora', timezone.now().time().isoformat())
        turno_id = request.data.get('turno_id', None)
        observaciones = request.data.get('observaciones', '')
        
        try:
            registro = RegistroAsistencia.objects.create(
                empleado_id=empleado_id,
                fecha=fecha,
                hora=hora,
                tipo='entrada',
                turno_id=turno_id,
                observaciones=observaciones,
                registrado_por=request.user,
                es_manual=True
            )
            serializer = self.get_serializer(registro)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['post'])
    def registrar_salida(self, request):
        """Registra una salida manual"""
        empleado_id = request.data.get('empleado_id')
        fecha = request.data.get('fecha', date.today().isoformat())
        hora = request.data.get('hora', timezone.now().time().isoformat())
        observaciones = request.data.get('observaciones', '')
        
        try:
            registro = RegistroAsistencia.objects.create(
                empleado_id=empleado_id,
                fecha=fecha,
                hora=hora,
                tipo='salida',
                observaciones=observaciones,
                registrado_por=request.user,
                es_manual=True
            )
            serializer = self.get_serializer(registro)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['get'])
    def por_empleado(self, request):
        """Obtiene todos los registros de un empleado"""
        empleado_id = request.query_params.get('empleado_id')
        if not empleado_id:
            return Response({'error': 'empleado_id es requerido'}, status=status.HTTP_400_BAD_REQUEST)
        
        registros = self.get_queryset().filter(empleado_id=empleado_id)
        serializer = self.get_serializer(registros, many=True)
        return Response(serializer.data)


class JustificacionViewSet(viewsets.ModelViewSet):
    queryset = Justificacion.objects.select_related('registro', 'aprobado_por').all()
    serializer_class = JustificacionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Justificacion.objects.select_related('registro', 'aprobado_por').all()
        aprobado = self.request.query_params.get('aprobado', None)
        if aprobado is not None:
            queryset = queryset.filter(aprobado=aprobado.lower() == 'true')
        return queryset

    @action(detail=True, methods=['post'])
    def aprobar(self, request, pk=None):
        """Aprueba una justificación"""
        justificacion = self.get_object()
        justificacion.aprobado = True
        justificacion.aprobado_por = request.user
        justificacion.fecha_aprobacion = timezone.now()
        justificacion.save()
        
        # Actualizar el estado del registro
        justificacion.registro.estado = 'justificada'
        justificacion.registro.save()
        
        serializer = self.get_serializer(justificacion)
        return Response(serializer.data)

