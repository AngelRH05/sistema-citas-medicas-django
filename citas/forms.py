from datetime import date, time
from django import forms
from .models import Cita, Doctor, Paciente, HistorialClinico


class CitaForm(forms.ModelForm):
    class Meta:
        model = Cita
        fields = '__all__'
        widgets = {
            'paciente': forms.Select(attrs={'class': 'form-select'}),
            'doctor': forms.Select(attrs={'class': 'form-select'}),
            'fecha': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
                'min': date.today().isoformat(),
            }),
            'hora': forms.TimeInput(attrs={
                'class': 'form-control',
                'type': 'time',
                'min': '08:00',
                'max': '18:00',
                'step': '1800',
            }),
            'estado': forms.Select(attrs={'class': 'form-select'}),
        }
        labels = {
            'paciente': 'Paciente',
            'doctor': 'Doctor',
            'fecha': 'Fecha',
            'hora': 'Hora',
            'estado': 'Estado',
        }

    def clean_fecha(self):
        fecha = self.cleaned_data['fecha']
        if fecha < date.today():
            raise forms.ValidationError("No se permiten citas en fechas pasadas.")
        return fecha

    def clean_hora(self):
        hora = self.cleaned_data['hora']

        hora_inicio = time(8, 0)
        hora_fin = time(18, 0)

        if hora < hora_inicio or hora > hora_fin:
            raise forms.ValidationError("La cita debe estar dentro del horario de atencion: 08:00 a 18:00.")

        if hora.minute not in [0, 30]:
            raise forms.ValidationError(
                "La cita solo puede registrarse en intervalos de 30 minutos."
            )

        return hora



class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = ['nombre', 'especialidad']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre del doctor',
            }),
            'especialidad': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Especialidad',
            }),
        }
        labels = {
            'nombre': 'Nombre',
            'especialidad': 'Especialidad',
        }

class PacienteForm(forms.ModelForm):
    class Meta:
        model = Paciente
        fields = ['nombre', 'dni', 'telefono', 'correo', 'direccion']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre completo',
            }),
            'dni': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'DNI',
                'maxlength': '8',
            }),
            'telefono': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Telefono',
            }),
            'correo': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'correo@ejemplo.com',
            }),
            'direccion': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Direccion',
            }),
        }
        labels = {
            'nombre': 'Nombre',
            'dni': 'DNI',
            'telefono': 'Telefono',
            'correo': 'Correo',
            'direccion': 'Direccion',
        }


class HistorialClinicoForm(forms.ModelForm):
    class Meta:
        model = HistorialClinico
        fields = ['diagnostico', 'tratamiento', 'observaciones']
        widgets = {
            'diagnostico': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Diagnostico del paciente',
            }),
            'tratamiento': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Tratamiento indicado',
            }),
            'observaciones': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Observaciones adicionales',
            }),
        }
        labels = {
            'diagnostico': 'Diagnostico',
            'tratamiento': 'Tratamiento',
            'observaciones': 'Observaciones',
        }
