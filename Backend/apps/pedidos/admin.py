from django.contrib import admin
from .models import Cliente, Pedido, ItemPedido


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'rfc', 'email', 'telefono', 'activo']
    list_filter = ['activo']
    search_fields = ['nombre', 'rfc', 'email']


class ItemPedidoInline(admin.TabularInline):
    model = ItemPedido
    extra = 1


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ['numero_pedido', 'cliente', 'fecha_pedido', 'estado', 'prioridad', 'total']
    list_filter = ['estado', 'prioridad', 'fecha_pedido']
    search_fields = ['numero_pedido', 'cliente__nombre']
    inlines = [ItemPedidoInline]
    readonly_fields = ['created_at', 'updated_at', 'subtotal', 'iva', 'total']
    date_hierarchy = 'fecha_pedido'


@admin.register(ItemPedido)
class ItemPedidoAdmin(admin.ModelAdmin):
    list_display = ['pedido', 'descripcion', 'cantidad', 'precio_unitario', 'subtotal']
    list_filter = ['pedido__estado']
    search_fields = ['descripcion', 'pedido__numero_pedido']

