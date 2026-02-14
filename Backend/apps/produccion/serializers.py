from rest_framework import serializers
from apps.empleados.serializers import EmpleadoSerializer
from apps.pedidos.serializers import PedidoSerializer
from .models import OrdenProduccion, AsignacionProduccion, RegistroProduccion


class OrdenProduccionSerializer(serializers.ModelSerializer):
    pedido = PedidoSerializer(read_only=True)
    pedido_id = serializers.IntegerField(write_only=True)
    supervisor = EmpleadoSerializer(read_only=True)
    supervisor_id = serializers.IntegerField(write_only=True, required=False, allow_null=True)
    creado_por_username = serializers.CharField(source='creado_por.username', read_only=True)

    class Meta:
        model = OrdenProduccion
        fields = [
            'id', 'numero_orden', 'pedido', 'pedido_id', 'fecha_inicio',
            'fecha_fin_estimada', 'fecha_fin_real', 'estado', 'descripcion',
            'supervisor', 'supervisor_id', 'creado_por', 'creado_por_username',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at', 'creado_por']


class AsignacionProduccionSerializer(serializers.ModelSerializer):
    orden = OrdenProduccionSerializer(read_only=True)
    orden_id = serializers.IntegerField(write_only=True)
    empleado = EmpleadoSerializer(read_only=True)
    empleado_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = AsignacionProduccion
        fields = [
            'id', 'orden', 'orden_id', 'empleado', 'empleado_id',
            'fecha_asignacion', 'horas_asignadas', 'horas_trabajadas',
            'notas', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']


class RegistroProduccionSerializer(serializers.ModelSerializer):
    orden = OrdenProduccionSerializer(read_only=True)
    orden_id = serializers.IntegerField(write_only=True)
    empleado = EmpleadoSerializer(read_only=True)
    empleado_id = serializers.IntegerField(write_only=True)
    registrado_por_username = serializers.CharField(source='registrado_por.username', read_only=True)

    class Meta:
        model = RegistroProduccion
        fields = [
            'id', 'orden', 'orden_id', 'empleado', 'empleado_id', 'fecha',
            'horas_trabajadas', 'cantidad_producida', 'observaciones',
            'registrado_por', 'registrado_por_username', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at', 'registrado_por']

