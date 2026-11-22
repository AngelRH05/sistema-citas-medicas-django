from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CitaFiltroForm, CitaForm
from .models import Cita, Doctor


def _doctor_usuario(user):
    if user.is_staff or user.is_superuser:
        return None
    try:
        return user.doctor_profile
    except Doctor.DoesNotExist as exc:
        raise PermissionDenied("Tu cuenta no tiene un rol habilitado para gestionar citas.") from exc


def _citas_visibles(user):
    doctor = _doctor_usuario(user)
    citas = Cita.objects.select_related("doctor").all()
    if doctor is not None:
        citas = citas.filter(doctor=doctor)
    return citas


@login_required
def lista_citas(request):
    citas = _citas_visibles(request.user)
    filtros = CitaFiltroForm(request.GET or None, user=request.user)
    if filtros.is_valid():
        fecha = filtros.cleaned_data["fecha"]
        doctor = filtros.cleaned_data["doctor"]
        estado = filtros.cleaned_data["estado"]
        if fecha:
            citas = citas.filter(fecha=fecha)
        if doctor:
            citas = citas.filter(doctor=doctor)
        if estado:
            citas = citas.filter(estado=estado)
    return render(request, "lista_citas.html", {"citas": citas.order_by("fecha", "hora"), "filtros": filtros})


@login_required
def crear_cita(request):
    _doctor_usuario(request.user)
    if request.method == "POST":
        form = CitaForm(request.POST, user=request.user)
        if form.is_valid():
            form.save()
            return redirect("lista")
    else:
        form = CitaForm(user=request.user)
    return render(request, "form_cita.html", {"form": form})


@login_required
def editar_cita(request, id):
    cita = get_object_or_404(_citas_visibles(request.user), id=id)
    if request.method == "POST":
        form = CitaForm(request.POST, instance=cita, user=request.user)
        if form.is_valid():
            form.save()
            return redirect("lista")
    else:
        form = CitaForm(instance=cita, user=request.user)
    return render(request, "form_cita.html", {"form": form})


@login_required
def eliminar_cita(request, id):
    cita = get_object_or_404(_citas_visibles(request.user), id=id)
    if request.method == "POST":
        cita.delete()
        return redirect("lista")
    return render(request, "confirmar_eliminacion.html", {"cita": cita})
