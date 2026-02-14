from rest_framework import serializers
from .models import Cliente, Pedido, ItemPedido


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = ['id', 'nombre', 'razon_social', 'rfc', 'email', 'telefono', 
                 'direccion', 'activo', 'created_at', 'updated_at']


class ItemPedidoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ItemPedido
        fields = ['id', 'descripcion', 'cantidad', 'precio_unitario', 'subtotal', 
                 'notas', 'created_at', 'updated_at']
        read_only_fields = ['subtotal', 'created_at', 'updated_at']


class PedidoSerializer(serializers.ModelSerializer):
    cliente = ClienteSerializer(read_only=True)
    cliente_id = serializers.IntegerField(write_only=True)
    items = ItemPedidoSerializer(many=True, read_only=True)
    creado_por_username = serializers.CharField(source='creado_por.username', read_only=True)

    class Meta:
        model = Pedido
        fields = [
            'id', 'numero_pedido', 'cliente', 'cliente_id', 'fecha_pedido',
            'fecha_entrega_estimada', 'fecha_entrega_real', 'estado', 'prioridad',
            'subtotal', 'iva', 'total', 'notas', 'creado_por', 'creado_por_username',
            'items', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at', 'creado_por', 'subtotal', 'iva', 'total']


class PedidoCreateSerializer(serializers.ModelSerializer):
    cliente_id = serializers.IntegerField()
    items = ItemPedidoSerializer(many=True, required=False)

    class Meta:
        model = Pedido
        fields = [
            'numero_pedido', 'cliente_id', 'fecha_pedido', 'fecha_entrega_estimada',
            'estado', 'prioridad', 'notas', 'items'
        ]

    def create(self, validated_data):
        items_data = validated_data.pop('items', [])
        pedido = Pedido.objects.create(**validated_data, creado_por=self.context['request'].user)
        
        for item_data in items_data:
            ItemPedido.objects.create(pedido=pedido, **item_data)
        
        pedido.calcular_total()
        return pedido

