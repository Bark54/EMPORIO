from rest_framework import serializers
from apps.empleados.serializers import EmpleadoSerializer
from .models import PeriodoNomina, ConceptoNomina, ReciboNomina, ConceptoRecibo


class PeriodoNominaSerializer(serializers.ModelSerializer):
    creado_por_username = serializers.CharField(source='creado_por.username', read_only=True)

    class Meta:
        model = PeriodoNomina
        fields = [
            'id', 'nombre', 'tipo', 'fecha_inicio', 'fecha_fin', 'fecha_pago',
            'estado', 'notas', 'creado_por', 'creado_por_username',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at', 'creado_por']


class ConceptoNominaSerializer(serializers.ModelSerializer):
    class Meta:
        model = ConceptoNomina
        fields = ['id', 'nombre', 'tipo', 'clave', 'descripcion', 'activo', 
                 'created_at', 'updated_at']


class ConceptoReciboSerializer(serializers.ModelSerializer):
    concepto = ConceptoNominaSerializer(read_only=True)
    concepto_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = ConceptoRecibo
        fields = ['id', 'concepto', 'concepto_id', 'cantidad', 'importe', 
                 'descripcion', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']


class ReciboNominaSerializer(serializers.ModelSerializer):
    periodo = PeriodoNominaSerializer(read_only=True)
    periodo_id = serializers.IntegerField(write_only=True)
    empleado = EmpleadoSerializer(read_only=True)
    empleado_id = serializers.IntegerField(write_only=True)
    conceptos = ConceptoReciboSerializer(many=True, read_only=True)
    creado_por_username = serializers.CharField(source='creado_por.username', read_only=True)

    class Meta:
        model = ReciboNomina
        fields = [
            'id', 'periodo', 'periodo_id', 'empleado', 'empleado_id',
            'dias_trabajados', 'horas_trabajadas', 'horas_extra',
            'total_percepciones', 'total_deducciones', 'neto_a_pagar',
            'notas', 'conceptos', 'creado_por', 'creado_por_username',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at', 'creado_por', 
                          'total_percepciones', 'total_deducciones', 'neto_a_pagar']

