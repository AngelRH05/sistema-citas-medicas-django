from datetime import date, time, timedelta

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .forms import CitaForm
from .models import Cita, Doctor


class CitasTests(TestCase):
    def setUp(self):
        self.doctor = Doctor.objects.create(nombre="Doctor de prueba", especialidad="General")
        self.otro_doctor = Doctor.objects.create(nombre="Otra doctora", especialidad="Pediatría")
        self.admin = User.objects.create_user(username="recepcion", password="prueba-segura", is_staff=True)
        self.client.force_login(self.admin)
        self.data = {
            "paciente": "Paciente ficticio",
            "doctor": self.doctor.pk,
            "fecha": (timezone.localdate() + timedelta(days=1)).isoformat(),
            "hora": "09:00",
            "duracion_minutos": 30,
            "estado": "Programada",
        }

    def crear_cita(self, **overrides):
        data = dict(self.data, **overrides)
        return Cita.objects.create(
            paciente=data["paciente"],
            doctor_id=data["doctor"],
            fecha=date.fromisoformat(data["fecha"]),
            hora=time.fromisoformat(data["hora"]),
            duracion_minutos=data["duracion_minutos"],
            estado=data["estado"],
        )

    def test_fechas_hoy_y_pasadas_se_rechazan(self):
        for days in (0, -1):
            with self.subTest(days=days):
                data = dict(self.data, fecha=(timezone.localdate() + timedelta(days=days)).isoformat())
                form = CitaForm(data=data)
                self.assertFalse(form.is_valid())
                self.assertIn("fecha", form.errors)

    def test_crear_editar_y_eliminar(self):
        self.assertRedirects(self.client.post(reverse("crear"), self.data), reverse("lista"))
        cita = Cita.objects.get()
        response = self.client.get(reverse("lista"))
        self.assertContains(response, "Paciente ficticio")
        self.assertContains(response, reverse("editar", args=[cita.pk]))
        self.assertContains(response, reverse("eliminar", args=[cita.pk]))
        self.assertEqual(self.client.get(reverse("editar", args=[cita.pk])).status_code, 200)
        self.assertRedirects(self.client.post(reverse("editar", args=[cita.pk]), dict(self.data, estado="Atendida")), reverse("lista"))
        cita.refresh_from_db()
        self.assertEqual(cita.estado, "Atendida")
        self.assertEqual(self.client.get(reverse("eliminar", args=[cita.pk])).status_code, 200)
        self.assertTrue(Cita.objects.filter(pk=cita.pk).exists())
        self.assertRedirects(self.client.post(reverse("eliminar", args=[cita.pk])), reverse("lista"))
        self.assertFalse(Cita.objects.exists())

    def test_estado_invalido_no_crea_cita(self):
        response = self.client.post(reverse("crear"), dict(self.data, estado="Inexistente"))
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Cita.objects.exists())

    def test_citas_inexistentes_devuelven_404(self):
        for name in ("editar", "eliminar"):
            self.assertEqual(self.client.get(reverse(name, args=[999])).status_code, 404)

    def test_listado_vacio(self):
        self.assertContains(self.client.get(reverse("lista")), "No hay citas que coincidan con los filtros.")

    def test_rutas_requieren_inicio_de_sesion(self):
        self.client.logout()
        for path in (reverse("lista"), reverse("crear"), reverse("editar", args=[1]), reverse("eliminar", args=[1])):
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 302)
                self.assertIn(reverse("login"), response.url)

    def test_usuario_sin_rol_no_ve_las_citas(self):
        usuario = User.objects.create_user(username="sin-rol", password="prueba-segura")
        self.client.force_login(usuario)
        self.assertEqual(self.client.get(reverse("lista")).status_code, 403)

    def test_doctor_solo_ve_y_gestiona_sus_citas(self):
        doctor_usuario = User.objects.create_user(username="doctor", password="prueba-segura")
        self.doctor.usuario = doctor_usuario
        self.doctor.save()
        propia = self.crear_cita()
        ajena = self.crear_cita(doctor=self.otro_doctor.pk, hora="10:00")
        self.client.force_login(doctor_usuario)

        response = self.client.get(reverse("lista"))
        self.assertContains(response, "Paciente ficticio")
        self.assertNotContains(response, reverse("editar", args=[ajena.pk]))
        self.assertEqual(self.client.get(reverse("editar", args=[ajena.pk])).status_code, 404)
        self.assertEqual(self.client.get(reverse("eliminar", args=[ajena.pk])).status_code, 404)
        data = dict(self.data, doctor=self.otro_doctor.pk, hora="11:00")
        response = self.client.post(reverse("crear"), data)
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Cita.objects.filter(doctor=self.otro_doctor, hora="11:00").exists())
        self.assertTrue(Cita.objects.filter(pk=propia.pk).exists())

    def test_filtro_por_fecha_doctor_y_estado(self):
        fecha = date.fromisoformat(self.data["fecha"])
        coincidencia = self.crear_cita()
        self.crear_cita(doctor=self.otro_doctor.pk, hora="10:00")
        self.crear_cita(estado="Atendida", hora="11:00")
        response = self.client.get(reverse("lista"), {
            "fecha": fecha.isoformat(), "doctor": self.doctor.pk, "estado": "Programada"
        })
        self.assertEqual(list(response.context["citas"]), [coincidencia])

    def test_no_permite_cruces_de_horario_para_el_mismo_doctor(self):
        self.crear_cita(hora="09:00", duracion_minutos=30)
        cruce = CitaForm(data=dict(self.data, hora="09:15"))
        adyacente = CitaForm(data=dict(self.data, hora="09:30"))
        mismo_horario_otro_doctor = CitaForm(data=dict(self.data, doctor=self.otro_doctor.pk, hora="09:00"))

        self.assertFalse(cruce.is_valid())
        self.assertIn("hora", cruce.errors)
        self.assertTrue(adyacente.is_valid())
        self.assertTrue(mismo_horario_otro_doctor.is_valid())

    def test_cita_cancelada_no_bloquea_el_horario(self):
        self.crear_cita(estado="Cancelada", hora="09:00")
        form = CitaForm(data=dict(self.data, hora="09:00"))
        self.assertTrue(form.is_valid(), form.errors)

    def test_cita_pasada_se_puede_marcar_atendida_sin_cambiar_fecha(self):
        cita = self.crear_cita(fecha=(timezone.localdate() - timedelta(days=1)).isoformat())
        data = dict(self.data, fecha=cita.fecha.isoformat(), estado="Atendida")
        form = CitaForm(data=data, instance=cita)
        self.assertTrue(form.is_valid(), form.errors)
