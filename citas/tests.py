from datetime import date, timedelta

from django.test import TestCase
from django.core.management import call_command
from django.contrib.auth import get_user_model

from .forms import CitaForm
from .models import Cita, Doctor, Paciente


class CitaFormTests(TestCase):
    def setUp(self):
        self.doctor = Doctor.objects.create(
            nombre='Ana Torres',
            especialidad='Medicina general',
        )
        self.paciente = Paciente.objects.create(
            nombre='Luis Perez',
            dni='12345678',
        )

    def test_no_permite_fecha_pasada(self):
        form = CitaForm(data={
            'paciente': self.paciente.id,
            'doctor': self.doctor.id,
            'fecha': date.today() - timedelta(days=1),
            'hora': '08:00',
            'estado': 'Programada',
        })

        self.assertFalse(form.is_valid())


        self.assertIn('fecha', form.errors)

    def test_no_permite_doble_reserva_para_mismo_doctor_fecha_y_hora(self):
        fecha = date.today() + timedelta(days=1)
        Cita.objects.create(
            paciente=self.paciente,
            doctor=self.doctor,
            fecha=fecha,
            hora='08:00',
            estado='Programada',
        )

        form = CitaForm(data={
            'paciente': self.paciente.id,
            'doctor': self.doctor.id,
            'fecha': fecha,
            'hora': '08:00',
            'estado': 'Programada',
        })

        self.assertFalse(form.is_valid())


class DemoTests(TestCase):
    def test_pantallas_principales_con_datos_demo_y_sesion(self):
        call_command('seed_demo', verbosity=0)
        self.assertEqual(self.client.get('/').status_code, 302)
        user = get_user_model().objects.create_user(username='prueba_local')
        self.client.force_login(user)
        for path in ('/', '/citas/', '/doctores/', '/pacientes/', '/calendario/', '/nuevo/'):
            with self.subTest(path=path):
                self.assertEqual(self.client.get(path).status_code, 200)

    def test_seed_demo_no_duplica_datos_ni_crea_credenciales(self):
        call_command('seed_demo', verbosity=0)
        call_command('seed_demo', verbosity=0)
        self.assertEqual(Doctor.objects.count(), 1)
        self.assertEqual(Paciente.objects.count(), 1)
        self.assertEqual(Cita.objects.count(), 1)
        self.assertEqual(get_user_model().objects.count(), 0)
