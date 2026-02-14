from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from apps.empleados.models import Empleado
from apps.pedidos.models import Pedido


class OrdenProduccion(models.Model):
    ESTADO_CHOICES = [
        ('pendiente', 'Pendiente'),
        ('en_proceso', 'En Proceso'),
        ('pausada', 'Pausada'),
        ('completada', 'Completada'),
        ('cancelada', 'Cancelada'),
    ]

    numero_orden = models.CharField(max_length=50, unique=True)
    pedido = models.ForeignKey(Pedido, on_delete=models.PROTECT, related_name='ordenes_produccion')
    fecha_inicio = models.DateField()
    fecha_fin_estimada = models.DateField()
    fecha_fin_real = models.DateField(null=True, blank=True)
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='pendiente')
    descripcion = models.TextField(blank=True)
    supervisor = models.ForeignKey(Empleado, on_delete=models.SET_NULL, null=True, blank=True, related_name='ordenes_supervisadas')
    creado_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='ordenes_creadas')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Orden de Producción'
        verbose_name_plural = 'Órdenes de Producción'
        ordering = ['-fecha_inicio', '-created_at']
        indexes = [
            models.Index(fields=['numero_orden']),
            models.Index(fields=['estado']),
            models.Index(fields=['fecha_inicio']),
        ]

    def __str__(self):
        return f"{self.numero_orden} - {self.pedido.numero_pedido}"


class AsignacionProduccion(models.Model):
    orden = models.ForeignKey(OrdenProduccion, on_delete=models.CASCADE, related_name='asignaciones')
    empleado = models.ForeignKey(Empleado, on_delete=models.CASCADE, related_name='asignaciones_produccion')
    fecha_asignacion = models.DateField()
    horas_asignadas = models.DecimalField(max_digits=5, decimal_places=2, validators=[MinValueValidator(0)])
    horas_trabajadas = models.DecimalField(max_digits=5, decimal_places=2, default=0, validators=[MinValueValidator(0)])
    notas = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Asignación de Producción'
        verbose_name_plural = 'Asignaciones de Producción'
        unique_together = [['orden', 'empleado', 'fecha_asignacion']]
        indexes = [
            models.Index(fields=['orden', 'empleado']),
            models.Index(fields=['fecha_asignacion']),
        ]

    def __str__(self):
        return f"{self.orden.numero_orden} - {self.empleado.numero_empleado}"


class RegistroProduccion(models.Model):
    orden = models.ForeignKey(OrdenProduccion, on_delete=models.CASCADE, related_name='registros')
    empleado = models.ForeignKey(Empleado, on_delete=models.CASCADE, related_name='registros_produccion')
    fecha = models.DateField()
    horas_trabajadas = models.DecimalField(max_digits=5, decimal_places=2, validators=[MinValueValidator(0)])
    cantidad_producida = models.DecimalField(max_digits=10, decimal_places=2, default=0, validators=[MinValueValidator(0)])
    observaciones = models.TextField(blank=True)
    registrado_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='producciones_registradas')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Registro de Producción'
        verbose_name_plural = 'Registros de Producción'
        ordering = ['-fecha', '-created_at']
        indexes = [
            models.Index(fields=['orden', 'empleado']),
            models.Index(fields=['fecha']),
        ]

    def __str__(self):
        return f"{self.orden.numero_orden} - {self.empleado.numero_empleado} - {self.fecha}"

