from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Departamento, Puesto, Empleado


class DepartamentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Departamento
        fields = ['id', 'nombre', 'descripcion', 'activo', 'created_at', 'updated_at']


class PuestoSerializer(serializers.ModelSerializer):
    departamento = DepartamentoSerializer(read_only=True)
    departamento_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = Puesto
        fields = ['id', 'nombre', 'departamento', 'departamento_id', 'descripcion', 
                 'salario_base', 'activo', 'created_at', 'updated_at']


class EmpleadoSerializer(serializers.ModelSerializer):
    puesto = PuestoSerializer(read_only=True)
    puesto_id = serializers.IntegerField(write_only=True)
    nombre_completo = serializers.CharField(read_only=True)
    usuario_username = serializers.CharField(source='usuario.username', read_only=True)

    class Meta:
        model = Empleado
        fields = [
            'id', 'numero_empleado', 'nombre', 'apellido_paterno', 'apellido_materno',
            'nombre_completo', 'fecha_nacimiento', 'curp', 'rfc', 'email', 'telefono',
            'direccion', 'puesto', 'puesto_id', 'fecha_ingreso', 'fecha_salida',
            'estado', 'tipo_contrato', 'salario', 'usuario', 'usuario_username',
            'foto', 'notas', 'activo', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at', 'created_by']


class EmpleadoCreateSerializer(serializers.ModelSerializer):
    puesto_id = serializers.IntegerField()

    class Meta:
        model = Empleado
        fields = [
            'numero_empleado', 'nombre', 'apellido_paterno', 'apellido_materno',
            'fecha_nacimiento', 'curp', 'rfc', 'email', 'telefono', 'direccion',
            'puesto_id', 'fecha_ingreso', 'fecha_salida', 'estado', 'tipo_contrato',
            'salario', 'notas', 'activo'
        ]

    def validate_numero_empleado(self, value):
        if Empleado.objects.filter(numero_empleado=value).exists():
            raise serializers.ValidationError("Este número de empleado ya existe.")
        return value

    def validate_email(self, value):
        if Empleado.objects.filter(email=value).exists():
            raise serializers.ValidationError("Este email ya está registrado.")
        return value

