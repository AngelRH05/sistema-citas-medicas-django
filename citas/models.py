from datetime import datetime, timedelta, time

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models

class Doctor(models.Model):
    nombre = models.CharField(max_length=100)
    especialidad = models.CharField(max_length=100)
    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="doctor_profile",
        help_text="Cuenta de Django que solo podrá consultar y gestionar las citas de este doctor.",
    )

    def __str__(self):
        return self.nombre

class Cita(models.Model):
    ESTADOS = (
        ("Programada", "Programada"),
        ("Atendida", "Atendida"),
        ("Cancelada", "Cancelada"),
    )
    DURACIONES = (
        (15, "15 minutos"),
        (30, "30 minutos"),
        (45, "45 minutos"),
        (60, "60 minutos"),
    )

    paciente = models.CharField(max_length=100)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    fecha = models.DateField()
    hora = models.TimeField(default=time(9, 0))
    duracion_minutos = models.PositiveSmallIntegerField(choices=DURACIONES, default=30)
    estado = models.CharField(max_length=100, choices=ESTADOS)

    def clean(self):
        super().clean()
        if not self.doctor_id or not self.fecha or not self.hora or not self.duracion_minutos:
            return
        if self.estado == "Cancelada":
            return

        inicio = datetime.combine(self.fecha, self.hora)
        fin = inicio + timedelta(minutes=self.duracion_minutos)
        if fin.date() != self.fecha:
            raise ValidationError({"hora": "La cita debe terminar el mismo día."})
        otras_citas = Cita.objects.filter(
            doctor_id=self.doctor_id,
            fecha=self.fecha,
        ).exclude(estado="Cancelada")
        if self.pk:
            otras_citas = otras_citas.exclude(pk=self.pk)

        for otra in otras_citas.only("hora", "duracion_minutos"):
            otro_inicio = datetime.combine(self.fecha, otra.hora)
            otro_fin = otro_inicio + timedelta(minutes=otra.duracion_minutos)
            if inicio < otro_fin and otro_inicio < fin:
                raise ValidationError({"hora": "El doctor ya tiene una cita que se cruza con ese horario."})

    def __str__(self):
        return f"{self.paciente} - {self.fecha} {self.hora:%H:%M}"
