from datetime import timedelta
from django.core.management.base import BaseCommand
from django.utils import timezone
from citas.models import Doctor, Cita


class Command(BaseCommand):
    help = "Crea datos ficticios para explorar la aplicación localmente."

    def handle(self, *args, **options):
        doctor, _ = Doctor.objects.get_or_create(nombre="Doctor de ejemplo", especialidad="Medicina general")
        Cita.objects.get_or_create(paciente="Paciente de ejemplo", doctor=doctor,
                                  fecha=timezone.localdate() + timedelta(days=7),
                                  defaults={"hora": "09:00", "estado": "Programada"})
        self.stdout.write(self.style.SUCCESS("Datos de demostración disponibles."))
