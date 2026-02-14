from rest_framework import serializers
from apps.empleados.serializers import EmpleadoSerializer
from .models import Turno, RegistroAsistencia, Justificacion


class TurnoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Turno
        fields = ['id', 'nombre', 'hora_entrada', 'hora_salida', 'descripcion', 'activo', 
                 'created_at', 'updated_at']


class RegistroAsistenciaSerializer(serializers.ModelSerializer):
    empleado = EmpleadoSerializer(read_only=True)
    empleado_id = serializers.IntegerField(write_only=True)
    turno = TurnoSerializer(read_only=True)
    turno_id = serializers.IntegerField(write_only=True, required=False, allow_null=True)
    registrado_por_username = serializers.CharField(source='registrado_por.username', read_only=True)

    class Meta:
        model = RegistroAsistencia
        fields = [
            'id', 'empleado', 'empleado_id', 'fecha', 'hora', 'tipo', 'turno', 'turno_id',
            'estado', 'observaciones', 'registrado_por', 'registrado_por_username',
            'es_manual', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at', 'registrado_por']


class JustificacionSerializer(serializers.ModelSerializer):
    registro = RegistroAsistenciaSerializer(read_only=True)
    registro_id = serializers.IntegerField(write_only=True)
    aprobado_por_username = serializers.CharField(source='aprobado_por.username', read_only=True)

    class Meta:
        model = Justificacion
        fields = [
            'id', 'registro', 'registro_id', 'tipo', 'motivo', 'archivo',
            'aprobado', 'aprobado_por', 'aprobado_por_username', 'fecha_aprobacion',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at', 'aprobado_por', 'fecha_aprobacion']

