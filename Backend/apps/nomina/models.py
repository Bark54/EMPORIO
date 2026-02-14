from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from decimal import Decimal
from apps.empleados.models import Empleado


class PeriodoNomina(models.Model):
    TIPO_CHOICES = [
        ('quincenal', 'Quincenal'),
        ('mensual', 'Mensual'),
    ]

    ESTADO_CHOICES = [
        ('abierto', 'Abierto'),
        ('calculado', 'Calculado'),
        ('cerrado', 'Cerrado'),
        ('pagado', 'Pagado'),
    ]

    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES, default='quincenal')
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    fecha_pago = models.DateField()
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='abierto')
    notas = models.TextField(blank=True)
    creado_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='periodos_creados')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Período de Nómina'
        verbose_name_plural = 'Períodos de Nómina'
        ordering = ['-fecha_inicio']
        unique_together = [['fecha_inicio', 'fecha_fin']]

    def __str__(self):
        return f"{self.nombre} ({self.fecha_inicio} - {self.fecha_fin})"


class ConceptoNomina(models.Model):
    TIPO_CHOICES = [
        ('percepcion', 'Percepción'),
        ('deduccion', 'Deducción'),
    ]

    CLAVE_CHOICES = [
        ('sueldo', 'Sueldo'),
        ('horas_extra', 'Horas Extra'),
        ('bono', 'Bono'),
        ('premio', 'Premio'),
        ('isr', 'ISR'),
        ('imss', 'IMSS'),
        ('infonavit', 'INFONAVIT'),
        ('prestamo', 'Préstamo'),
        ('otro', 'Otro'),
    ]

    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    clave = models.CharField(max_length=20, choices=CLAVE_CHOICES, default='otro')
    descripcion = models.TextField(blank=True)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Concepto de Nómina'
        verbose_name_plural = 'Conceptos de Nómina'
        ordering = ['tipo', 'nombre']

    def __str__(self):
        return f"{self.get_tipo_display()} - {self.nombre}"


class ReciboNomina(models.Model):
    periodo = models.ForeignKey(PeriodoNomina, on_delete=models.CASCADE, related_name='recibos')
    empleado = models.ForeignKey(Empleado, on_delete=models.CASCADE, related_name='recibos_nomina')
    dias_trabajados = models.DecimalField(max_digits=5, decimal_places=2, default=0, validators=[MinValueValidator(0)])
    horas_trabajadas = models.DecimalField(max_digits=6, decimal_places=2, default=0, validators=[MinValueValidator(0)])
    horas_extra = models.DecimalField(max_digits=5, decimal_places=2, default=0, validators=[MinValueValidator(0)])
    
    # Totales
    total_percepciones = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    total_deducciones = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    neto_a_pagar = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    
    notas = models.TextField(blank=True)
    creado_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='recibos_creados')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Recibo de Nómina'
        verbose_name_plural = 'Recibos de Nómina'
        unique_together = [['periodo', 'empleado']]
        indexes = [
            models.Index(fields=['periodo', 'empleado']),
            models.Index(fields=['periodo']),
        ]

    def __str__(self):
        return f"{self.periodo.nombre} - {self.empleado.numero_empleado}"

    def calcular_totales(self):
        """Calcula los totales del recibo basado en los conceptos"""
        self.total_percepciones = sum(
            item.importe for item in self.conceptos.filter(concepto__tipo='percepcion')
        )
        self.total_deducciones = sum(
            item.importe for item in self.conceptos.filter(concepto__tipo='deduccion')
        )
        self.neto_a_pagar = self.total_percepciones - self.total_deducciones
        self.save()


class ConceptoRecibo(models.Model):
    recibo = models.ForeignKey(ReciboNomina, on_delete=models.CASCADE, related_name='conceptos')
    concepto = models.ForeignKey(ConceptoNomina, on_delete=models.PROTECT, related_name='conceptos_recibos')
    cantidad = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('1.00'), validators=[MinValueValidator(0)])
    importe = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0)])
    descripcion = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Concepto de Recibo'
        verbose_name_plural = 'Conceptos de Recibo'
        ordering = ['concepto__tipo', 'concepto__nombre']

    def __str__(self):
        return f"{self.recibo} - {self.concepto.nombre}"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.recibo.calcular_totales()

    def delete(self, *args, **kwargs):
        recibo = self.recibo
        super().delete(*args, **kwargs)
        recibo.calcular_totales()

