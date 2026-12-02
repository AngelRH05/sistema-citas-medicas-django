
from django.contrib import admin
from .models import Doctor, Cita, Paciente, HistorialClinico


@admin.register(Cita)
class CitaAdmin(admin.ModelAdmin):

    list_display = (
        'paciente',
        'doctor',
        'fecha',
        'hora',
        'estado'
    )

    search_fields = (
        'paciente__nombre',
        'paciente__dni',
    )

    list_filter = (
        'estado',
        'doctor',
        'fecha'
    )


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):

    list_display = (
        'nombre',
        'especialidad'
    )

    search_fields = (
        'nombre',
        'especialidad'
    )


@admin.register(Paciente)
class PacienteAdmin(admin.ModelAdmin):

    list_display = (
        'nombre',
        'dni',
        'telefono',
        'correo',
    )

    search_fields = (
        'nombre',
        'dni',
    )

@admin.register(HistorialClinico)
class HistorialClinicoAdmin(admin.ModelAdmin):
    list_display = ('cita', 'fecha_registro')
    search_fields = (
        'cita__paciente__nombre',
        'diagnostico',
        'tratamiento',
    )