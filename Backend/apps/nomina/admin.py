from django.contrib import admin
from .models import PeriodoNomina, ConceptoNomina, ReciboNomina, ConceptoRecibo


@admin.register(PeriodoNomina)
class PeriodoNominaAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'tipo', 'fecha_inicio', 'fecha_fin', 'fecha_pago', 'estado']
    list_filter = ['tipo', 'estado', 'fecha_inicio']
    search_fields = ['nombre']
    readonly_fields = ['created_at', 'updated_at']
    date_hierarchy = 'fecha_inicio'


@admin.register(ConceptoNomina)
class ConceptoNominaAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'tipo', 'clave', 'activo']
    list_filter = ['tipo', 'clave', 'activo']
    search_fields = ['nombre']


class ConceptoReciboInline(admin.TabularInline):
    model = ConceptoRecibo
    extra = 1


@admin.register(ReciboNomina)
class ReciboNominaAdmin(admin.ModelAdmin):
    list_display = ['periodo', 'empleado', 'dias_trabajados', 'total_percepciones', 
                   'total_deducciones', 'neto_a_pagar']
    list_filter = ['periodo', 'periodo__estado']
    search_fields = ['empleado__numero_empleado', 'empleado__nombre']
    inlines = [ConceptoReciboInline]
    readonly_fields = ['total_percepciones', 'total_deducciones', 'neto_a_pagar', 
                      'created_at', 'updated_at']


@admin.register(ConceptoRecibo)
class ConceptoReciboAdmin(admin.ModelAdmin):
    list_display = ['recibo', 'concepto', 'cantidad', 'importe']
    list_filter = ['concepto__tipo', 'concepto__clave']
    search_fields = ['recibo__empleado__numero_empleado']

