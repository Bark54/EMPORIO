from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q
from .models import Cliente, Pedido, ItemPedido
from .serializers import ClienteSerializer, PedidoSerializer, PedidoCreateSerializer, ItemPedidoSerializer


class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Cliente.objects.all()
        activo = self.request.query_params.get('activo', None)
        search = self.request.query_params.get('search', None)
        
        if activo is not None:
            queryset = queryset.filter(activo=activo.lower() == 'true')
        if search:
            queryset = queryset.filter(
                Q(nombre__icontains=search) |
                Q(rfc__icontains=search) |
                Q(email__icontains=search)
            )
        return queryset


class PedidoViewSet(viewsets.ModelViewSet):
    queryset = Pedido.objects.select_related('cliente', 'creado_por').prefetch_related('items').all()
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.action == 'create':
            return PedidoCreateSerializer
        return PedidoSerializer

    def get_queryset(self):
        queryset = Pedido.objects.select_related('cliente', 'creado_por').prefetch_related('items').all()
        
        # Filtros
        cliente_id = self.request.query_params.get('cliente', None)
        estado = self.request.query_params.get('estado', None)
        prioridad = self.request.query_params.get('prioridad', None)
        fecha_desde = self.request.query_params.get('fecha_desde', None)
        fecha_hasta = self.request.query_params.get('fecha_hasta', None)
        search = self.request.query_params.get('search', None)
        
        if cliente_id:
            queryset = queryset.filter(cliente_id=cliente_id)
        if estado:
            queryset = queryset.filter(estado=estado)
        if prioridad:
            queryset = queryset.filter(prioridad=prioridad)
        if fecha_desde:
            queryset = queryset.filter(fecha_pedido__gte=fecha_desde)
        if fecha_hasta:
            queryset = queryset.filter(fecha_pedido__lte=fecha_hasta)
        if search:
            queryset = queryset.filter(
                Q(numero_pedido__icontains=search) |
                Q(cliente__nombre__icontains=search)
            )
        
        return queryset

    def perform_create(self, serializer):
        serializer.save(creado_por=self.request.user)

    @action(detail=True, methods=['post'])
    def cambiar_estado(self, request, pk=None):
        """Cambia el estado de un pedido"""
        pedido = self.get_object()
        nuevo_estado = request.data.get('estado')
        
        if nuevo_estado not in dict(Pedido.ESTADO_CHOICES):
            return Response(
                {'error': 'Estado inválido'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        pedido.estado = nuevo_estado
        if nuevo_estado == 'completado' and not pedido.fecha_entrega_real:
            from django.utils import timezone
            pedido.fecha_entrega_real = timezone.now().date()
        pedido.save()
        
        serializer = self.get_serializer(pedido)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def agregar_item(self, request, pk=None):
        """Agrega un item a un pedido"""
        pedido = self.get_object()
        serializer = ItemPedidoSerializer(data=request.data)
        
        if serializer.is_valid():
            serializer.save(pedido=pedido)
            pedido.calcular_total()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['get'])
    def pendientes(self, request):
        """Lista todos los pedidos pendientes"""
        pedidos = self.get_queryset().filter(estado='pendiente')
        serializer = self.get_serializer(pedidos, many=True)
        return Response(serializer.data)


class ItemPedidoViewSet(viewsets.ModelViewSet):
    queryset = ItemPedido.objects.select_related('pedido').all()
    serializer_class = ItemPedidoSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = ItemPedido.objects.select_related('pedido').all()
        pedido_id = self.request.query_params.get('pedido', None)
        if pedido_id:
            queryset = queryset.filter(pedido_id=pedido_id)
        return queryset

    def perform_update(self, serializer):
        instance = serializer.save()
        instance.pedido.calcular_total()

    def perform_destroy(self, instance):
        pedido = instance.pedido
        instance.delete()
        pedido.calcular_total()

