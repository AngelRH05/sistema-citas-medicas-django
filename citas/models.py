from django.db import models
from datetime import time


class Paciente(models.Model):
    nombre = models.CharField(max_length=100)
    dni = models.CharField(max_length=8, unique=True)
    telefono = models.CharField(max_length=15, blank=True)
    correo = models.EmailField(blank=True)
    direccion = models.CharField(max_length=150, blank=True)

    def __str__(self):
        return f"{self.nombre} - DNI: {self.dni}"

    class Meta:
        ordering = ['nombre']


class Doctor(models.Model):
    nombre = models.CharField(max_length=100)
    especialidad = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.nombre} - {self.especialidad}"

    class Meta:
        ordering = ['nombre']


class Cita(models.Model):
    ESTADOS = (
        ('Programada', 'Programada'),
        ('Atendida', 'Atendida'),
        ('Cancelada', 'Cancelada'),
    )

    paciente = models.ForeignKey(Paciente, on_delete=models.PROTECT)
    doctor = models.ForeignKey(Doctor, on_delete=models.PROTECT)
    fecha = models.DateField()
    estado = models.CharField(max_length=100, choices=ESTADOS, default='Programada')
    hora = models.TimeField(default=time(8, 0))

    def __str__(self):
        return f"{self.paciente} - {self.doctor} - {self.fecha} {self.hora:%H:%M}"

    class Meta:
        unique_together = ('doctor', 'fecha', 'hora')
        ordering = ['fecha', 'hora']


class HistorialClinico(models.Model):
    cita = models.OneToOneField(
        Cita,
        on_delete=models.CASCADE,
        related_name='historial'
    )
    diagnostico = models.TextField()
    tratamiento = models.TextField()
    observaciones = models.TextField(blank=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Historial de {self.cita.paciente}"