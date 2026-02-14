from django.db import models
from django.contrib.auth.models import User
from apps.empleados.models import Empleado


class Turno(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    hora_entrada = models.TimeField()
    hora_salida = models.TimeField()
    descripcion = models.TextField(blank=True)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Turno'
        verbose_name_plural = 'Turnos'
        ordering = ['hora_entrada']

    def __str__(self):
        return f"{self.nombre} ({self.hora_entrada} - {self.hora_salida})"


class RegistroAsistencia(models.Model):
    TIPO_CHOICES = [
        ('entrada', 'Entrada'),
        ('salida', 'Salida'),
    ]

    ESTADO_CHOICES = [
        ('normal', 'Normal'),
        ('tardanza', 'Tardanza'),
        ('falta', 'Falta'),
        ('justificada', 'Justificada'),
    ]

    empleado = models.ForeignKey(Empleado, on_delete=models.CASCADE, related_name='registros_asistencia')
    fecha = models.DateField()
    hora = models.TimeField()
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES)
    turno = models.ForeignKey(Turno, on_delete=models.SET_NULL, null=True, blank=True, related_name='registros')
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='normal')
    observaciones = models.TextField(blank=True)
    registrado_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='asistencias_registradas')
    es_manual = models.BooleanField(default=False)  # True si fue registrado manualmente
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Registro de Asistencia'
        verbose_name_plural = 'Registros de Asistencia'
        ordering = ['-fecha', '-hora']
        unique_together = [['empleado', 'fecha', 'tipo']]
        indexes = [
            models.Index(fields=['empleado', 'fecha']),
            models.Index(fields=['fecha']),
            models.Index(fields=['estado']),
        ]

    def __str__(self):
        return f"{self.empleado.numero_empleado} - {self.fecha} - {self.get_tipo_display()}"


class Justificacion(models.Model):
    TIPO_CHOICES = [
        ('retardo', 'Retardo'),
        ('falta', 'Falta'),
        ('salida_anticipada', 'Salida Anticipada'),
    ]

    registro = models.ForeignKey(RegistroAsistencia, on_delete=models.CASCADE, related_name='justificaciones')
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    motivo = models.TextField()
    archivo = models.FileField(upload_to='asistencia/justificaciones/', blank=True, null=True)
    aprobado = models.BooleanField(default=False)
    aprobado_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='justificaciones_aprobadas')
    fecha_aprobacion = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Justificación'
        verbose_name_plural = 'Justificaciones'
        ordering = ['-created_at']

    def __str__(self):
        return f"Justificación - {self.registro.empleado.numero_empleado} - {self.get_tipo_display()}"

