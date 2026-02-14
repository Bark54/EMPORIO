from django.contrib import admin
from .models import Departamento, Puesto, Empleado


@admin.register(Departamento)
class DepartamentoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'activo', 'created_at']
    list_filter = ['activo']
    search_fields = ['nombre']


@admin.register(Puesto)
class PuestoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'departamento', 'salario_base', 'activo']
    list_filter = ['departamento', 'activo']
    search_fields = ['nombre']


@admin.register(Empleado)
class EmpleadoAdmin(admin.ModelAdmin):
    list_display = ['numero_empleado', 'nombre_completo', 'puesto', 'estado', 'fecha_ingreso']
    list_filter = ['estado', 'tipo_contrato', 'puesto__departamento', 'activo']
    search_fields = ['numero_empleado', 'nombre', 'apellido_paterno', 'apellido_materno', 'email']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Información Personal', {
            'fields': ('numero_empleado', 'nombre', 'apellido_paterno', 'apellido_materno', 
                      'fecha_nacimiento', 'curp', 'rfc', 'foto')
        }),
        ('Contacto', {
            'fields': ('email', 'telefono', 'direccion')
        }),
        ('Información Laboral', {
            'fields': ('puesto', 'fecha_ingreso', 'fecha_salida', 'estado', 
                      'tipo_contrato', 'salario', 'usuario')
        }),
        ('Otros', {
            'fields': ('notas', 'activo', 'created_by', 'created_at', 'updated_at')
        }),
    )

