from django import forms
from django.utils import timezone
from .models import Cita, Doctor


class CitaForm(forms.ModelForm):
    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        if user and not (user.is_staff or user.is_superuser):
            try:
                doctor = user.doctor_profile
            except Doctor.DoesNotExist:
                self.fields["doctor"].queryset = Doctor.objects.none()
            else:
                self.fields["doctor"].queryset = Doctor.objects.filter(pk=doctor.pk)

    class Meta:
        model = Cita
        fields = ("paciente", "doctor", "fecha", "hora", "duracion_minutos", "estado")

    def clean_fecha(self):
        fecha = self.cleaned_data['fecha']
        if fecha <= timezone.localdate() and not (self.instance.pk and fecha == self.instance.fecha):
            raise forms.ValidationError("La fecha de la cita debe ser posterior a hoy.")
        return fecha


class CitaFiltroForm(forms.Form):
    fecha = forms.DateField(required=False, label="Fecha", widget=forms.DateInput(attrs={"type": "date"}))
    doctor = forms.ModelChoiceField(queryset=Doctor.objects.all(), required=False, label="Doctor")
    estado = forms.ChoiceField(
        required=False,
        label="Estado",
        choices=(("", "Todos los estados"),) + Cita.ESTADOS,
    )

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        if user and not (user.is_staff or user.is_superuser):
            try:
                doctor = user.doctor_profile
            except Doctor.DoesNotExist:
                self.fields["doctor"].queryset = Doctor.objects.none()
            else:
                self.fields["doctor"].queryset = Doctor.objects.filter(pk=doctor.pk)
