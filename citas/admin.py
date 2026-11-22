
from django.contrib import admin
from .forms import CitaForm
from .models import Doctor, Cita


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ("nombre", "especialidad", "usuario")
    search_fields = ("nombre", "especialidad", "usuario__username")


@admin.register(Cita)
class CitaAdmin(admin.ModelAdmin):
    form = CitaForm
    list_display = ("paciente", "doctor", "fecha", "hora", "duracion_minutos", "estado")
    list_filter = ("estado", "doctor", "fecha")
    search_fields = ("paciente", "doctor__nombre")
    date_hierarchy = "fecha"
