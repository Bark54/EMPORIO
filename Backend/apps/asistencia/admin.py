from django.contrib import admin
from .models import Turno, RegistroAsistencia, Justificacion


@admin.register(Turno)
class TurnoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'hora_entrada', 'hora_salida', 'activo']
    list_filter = ['activo']
    search_fields = ['nombre']


@admin.register(RegistroAsistencia)
class RegistroAsistenciaAdmin(admin.ModelAdmin):
    list_display = ['empleado', 'fecha', 'hora', 'tipo', 'estado', 'es_manual']
    list_filter = ['tipo', 'estado', 'es_manual', 'fecha']
    search_fields = ['empleado__numero_empleado', 'empleado__nombre']
    date_hierarchy = 'fecha'
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Justificacion)
class JustificacionAdmin(admin.ModelAdmin):
    list_display = ['registro', 'tipo', 'aprobado', 'aprobado_por', 'fecha_aprobacion']
    list_filter = ['tipo', 'aprobado']
    search_fields = ['registro__empleado__numero_empleado']

