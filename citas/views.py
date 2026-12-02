from datetime import date
import calendar

from django.db.models import ProtectedError
from django.shortcuts import render, get_object_or_404, redirect
from .forms import CitaForm, DoctorForm, PacienteForm, HistorialClinicoForm
from .models import Cita, Doctor, Paciente, HistorialClinico
from django.contrib.auth.decorators import login_required
from django.contrib import messages

# Create your views here.
@login_required
def lista_citas(request):
    buscar = request.GET.get('buscar', '').strip()
    doctor_id = request.GET.get('doctor', '')
    estado = request.GET.get('estado', '')
    fecha = request.GET.get('fecha', '')

    citas = Cita.objects.select_related('doctor', 'paciente')
    doctores = Doctor.objects.all()

    if buscar:
        citas = citas.filter(paciente__nombre__icontains=buscar)

    if doctor_id:
        citas = citas.filter(doctor_id=doctor_id)

    if estado:
        citas = citas.filter(estado=estado)

    if fecha:
        citas = citas.filter(fecha=fecha)

    return render(request, 'lista_citas.html', {
        'citas': citas,
        'buscar': buscar,
        'doctores': doctores,
        'doctor_id': doctor_id,
        'estado': estado,
        'fecha': fecha,
        'estados': Cita.ESTADOS,
    })


@login_required
def crear_cita(request):
    if request.method == 'POST':
        form = CitaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cita creada correctamente')
            return redirect('lista')
    else:
        form = CitaForm()
    return render(request, 'form_cita.html', {'form': form, 'titulo': 'Nueva Cita'})


@login_required
def editar_cita(request, id):
    cita = get_object_or_404(Cita, id=id)
    if request.method == 'POST':
        form = CitaForm(request.POST, instance=cita)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cita actualizada')
            return redirect('lista')
    else:
        form = CitaForm(instance=cita)
    return render(request, 'form_cita.html', {'form': form, 'titulo': 'Editar Cita'})


@login_required
def eliminar_cita(request, id):
    cita = get_object_or_404(Cita, id=id)
    if request.method == 'POST':
        cita.delete()
        messages.success(request, 'Cita eliminada')
        return redirect('lista')
    return render(request, 'confirmar_eliminacion.html', {'cita': cita})

@login_required
def detalle_cita(request, id):
    cita = get_object_or_404(
        Cita.objects.select_related('paciente', 'doctor'),
        id=id
    )

    return render(request, 'detalle_cita.html', {
        'cita': cita,
    })

@login_required
def lista_doctores(request):
    doctores = Doctor.objects.all()
    return render(request, 'lista_doctores.html', {'doctores': doctores})


@login_required
def crear_doctor(request):
    if request.method == 'POST':
        form = DoctorForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Doctor creado correctamente')
            return redirect('lista_doctores')
    else:
        form = DoctorForm()

    return render(request, 'form_doctor.html', {
        'form': form,
        'titulo': 'Nuevo Doctor',
    })


@login_required
def editar_doctor(request, id):
    doctor = get_object_or_404(Doctor, id=id)

    if request.method == 'POST':
        form = DoctorForm(request.POST, instance=doctor)
        if form.is_valid():
            form.save()
            messages.success(request, 'Doctor actualizado correctamente')
            return redirect('lista_doctores')
    else:
        form = DoctorForm(instance=doctor)

    return render(request, 'form_doctor.html', {
        'form': form,
        'titulo': 'Editar Doctor',
    })


@login_required
def eliminar_doctor(request, id):
    doctor = get_object_or_404(Doctor, id=id)

    if request.method == 'POST':
        try:
            doctor.delete()
            messages.success(request, 'Doctor eliminado correctamente')
        except ProtectedError:
            messages.error(request, 'No se puede eliminar este doctor porque tiene citas registradas')

        return redirect('lista_doctores')

    return render(request, 'confirmar_eliminacion_doctor.html', {
        'doctor': doctor,
    })

@login_required
def lista_pacientes(request):
    buscar = request.GET.get('buscar', '').strip()

    pacientes = Paciente.objects.all()

    if buscar:
        pacientes = pacientes.filter(nombre__icontains=buscar)

    return render(request, 'lista_pacientes.html', {
        'pacientes': pacientes,
        'buscar': buscar,
    })


@login_required
def crear_paciente(request):
    if request.method == 'POST':
        form = PacienteForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Paciente creado correctamente')
            return redirect('lista_pacientes')
    else:
        form = PacienteForm()

    return render(request, 'form_paciente.html', {
        'form': form,
        'titulo': 'Nuevo Paciente',
    })


@login_required
def editar_paciente(request, id):
    paciente = get_object_or_404(Paciente, id=id)

    if request.method == 'POST':
        form = PacienteForm(request.POST, instance=paciente)

        if form.is_valid():
            form.save()
            messages.success(request, 'Paciente actualizado correctamente')
            return redirect('lista_pacientes')
    else:
        form = PacienteForm(instance=paciente)

    return render(request, 'form_paciente.html', {
        'form': form,
        'titulo': 'Editar Paciente',
    })


@login_required
def eliminar_paciente(request, id):
    paciente = get_object_or_404(Paciente, id=id)

    if request.method == 'POST':
        try:
            paciente.delete()
            messages.success(request, 'Paciente eliminado correctamente')
        except ProtectedError:
            messages.error(request, 'No se puede eliminar este paciente porque tiene citas registradas')

        return redirect('lista_pacientes')

    return render(request, 'confirmar_eliminacion_paciente.html', {
        'paciente': paciente,
    })

@login_required
def detalle_paciente(request, id):
    paciente = get_object_or_404(Paciente, id=id)

    citas = (
        Cita.objects
        .select_related('doctor', 'historial')
        .filter(paciente=paciente)
        .order_by('-fecha', '-hora')
    )

    return render(request, 'detalle_paciente.html', {
        'paciente': paciente,
        'citas': citas,
    })


@login_required
def dashboard(request):
    hoy = date.today()

    total_citas = Cita.objects.count()
    total_doctores = Doctor.objects.count()
    total_pacientes = Paciente.objects.count()

    citas_hoy = Cita.objects.filter(fecha=hoy).count()
    citas_programadas = Cita.objects.filter(estado='Programada').count()
    citas_atendidas = Cita.objects.filter(estado='Atendida').count()
    citas_canceladas = Cita.objects.filter(estado='Cancelada').count()

    proximas_citas = (
        Cita.objects
        .select_related('paciente', 'doctor')
        .filter(fecha__gte=hoy)
        .order_by('fecha', 'hora')[:6]
    )

    citas_de_hoy = (
        Cita.objects
        .select_related('paciente', 'doctor')
        .filter(fecha=hoy)
        .order_by('hora')[:6]
    )

    return render(request, 'dashboard.html', {
        'total_citas': total_citas,
        'total_doctores': total_doctores,
        'total_pacientes': total_pacientes,
        'citas_hoy': citas_hoy,
        'citas_programadas': citas_programadas,
        'citas_atendidas': citas_atendidas,
        'citas_canceladas': citas_canceladas,
        'proximas_citas': proximas_citas,
        'citas_de_hoy': citas_de_hoy,
    })


@login_required
def crear_historial(request, cita_id):
    cita = get_object_or_404(Cita, id=cita_id)

    if hasattr(cita, 'historial'):
        messages.info(request, 'Esta cita ya tiene historial clinico')
        return redirect('detalle_cita', id=cita.id)

    if request.method == 'POST':
        form = HistorialClinicoForm(request.POST)

        if form.is_valid():
            historial = form.save(commit=False)
            historial.cita = cita
            historial.save()

            cita.estado = 'Atendida'
            cita.save()

            messages.success(request, 'Historial clinico registrado correctamente')
            return redirect('detalle_cita', id=cita.id)
    else:
        form = HistorialClinicoForm()

    return render(request, 'form_historial.html', {
        'form': form,
        'cita': cita,
        'titulo': 'Registrar Historial Clinico',
    })


@login_required
def editar_historial(request, cita_id):
    cita = get_object_or_404(Cita, id=cita_id)
    historial = get_object_or_404(HistorialClinico, cita=cita)

    if request.method == 'POST':
        form = HistorialClinicoForm(request.POST, instance=historial)

        if form.is_valid():
            form.save()
            messages.success(request, 'Historial clinico actualizado correctamente')
            return redirect('detalle_cita', id=cita.id)
    else:
        form = HistorialClinicoForm(instance=historial)

    return render(request, 'form_historial.html', {
        'form': form,
        'cita': cita,
        'titulo': 'Editar Historial Clinico',
    })

@login_required
def calendario_citas(request):
    hoy = date.today()

    anio = int(request.GET.get('anio', hoy.year))
    mes = int(request.GET.get('mes', hoy.month))

    citas = (
        Cita.objects
        .select_related('paciente', 'doctor')
        .filter(fecha__year=anio, fecha__month=mes)
        .order_by('fecha', 'hora')
    )

    citas_por_dia = {}
    for cita in citas:
        citas_por_dia.setdefault(cita.fecha.day, []).append(cita)

    calendario = calendar.Calendar(firstweekday=0)
    semanas = calendario.monthdayscalendar(anio, mes)

    mes_anterior = mes - 1
    anio_anterior = anio

    if mes_anterior == 0:
        mes_anterior = 12
        anio_anterior -= 1

    mes_siguiente = mes + 1
    anio_siguiente = anio

    if mes_siguiente == 13:
        mes_siguiente = 1
        anio_siguiente += 1

    return render(request, 'calendario_citas.html', {
        'semanas': semanas,
        'citas_por_dia': citas_por_dia,
        'mes': mes,
        'anio': anio,
        'mes_anterior': mes_anterior,
        'anio_anterior': anio_anterior,
        'mes_siguiente': mes_siguiente,
        'anio_siguiente': anio_siguiente,
        'hoy': hoy,
    })
