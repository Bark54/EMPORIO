from django.contrib import admin
from .models import OrdenProduccion, AsignacionProduccion, RegistroProduccion


class AsignacionProduccionInline(admin.TabularInline):
    model = AsignacionProduccion
    extra = 1


class RegistroProduccionInline(admin.TabularInline):
    model = RegistroProduccion
    extra = 1
    readonly_fields = ['created_at', 'updated_at']


@admin.register(OrdenProduccion)
class OrdenProduccionAdmin(admin.ModelAdmin):
    list_display = ['numero_orden', 'pedido', 'fecha_inicio', 'estado', 'supervisor']
    list_filter = ['estado', 'fecha_inicio']
    search_fields = ['numero_orden', 'pedido__numero_pedido']
    inlines = [AsignacionProduccionInline, RegistroProduccionInline]
    readonly_fields = ['created_at', 'updated_at']
    date_hierarchy = 'fecha_inicio'


@admin.register(AsignacionProduccion)
class AsignacionProduccionAdmin(admin.ModelAdmin):
    list_display = ['orden', 'empleado', 'fecha_asignacion', 'horas_asignadas', 'horas_trabajadas']
    list_filter = ['fecha_asignacion', 'orden__estado']
    search_fields = ['orden__numero_orden', 'empleado__numero_empleado']


@admin.register(RegistroProduccion)
class RegistroProduccionAdmin(admin.ModelAdmin):
    list_display = ['orden', 'empleado', 'fecha', 'horas_trabajadas', 'cantidad_producida']
    list_filter = ['fecha', 'orden__estado']
    search_fields = ['orden__numero_orden', 'empleado__numero_empleado']
    readonly_fields = ['created_at', 'updated_at']

