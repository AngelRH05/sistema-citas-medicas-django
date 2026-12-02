from datetime import date, time, timedelta

from django.core.management.base import BaseCommand
from django.db import transaction

from citas.models import Cita, Doctor, Paciente


class Command(BaseCommand):
    help = 'Añade datos ficticios de demostración sin crear cuentas ni contraseñas.'

    @transaction.atomic
    def handle(self, *args, **options):
        doctor, _ = Doctor.objects.get_or_create(
            nombre='Médico de demostración', especialidad='Medicina general (demo)'
        )
        paciente, _ = Paciente.objects.get_or_create(
            dni='DEMO0001', defaults={'nombre': 'Paciente ficticio de demostración'}
        )
        Cita.objects.get_or_create(
            doctor=doctor, fecha=date.today() + timedelta(days=1), hora=time(9, 0),
            defaults={'paciente': paciente, 'estado': 'Programada'},
        )
        self.stdout.write(self.style.SUCCESS('Datos ficticios listos. Crea tu cuenta con createsuperuser.'))
