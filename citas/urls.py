
from . import views
from django.urls import path
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('citas/', views.lista_citas, name='lista'),
    path('citas/<int:id>/', views.detalle_cita, name='detalle_cita'),
    path('nuevo/', views.crear_cita, name='crear'),
    path('editar/<int:id>/', views.editar_cita, name='editar'),
    path('eliminar/<int:id>/', views.eliminar_cita, name='eliminar'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('doctores/', views.lista_doctores, name='lista_doctores'),
    path('doctores/nuevo/', views.crear_doctor, name='crear_doctor'),
    path('doctores/editar/<int:id>/', views.editar_doctor, name='editar_doctor'),
    path('doctores/eliminar/<int:id>/', views.eliminar_doctor, name='eliminar_doctor'),
    path('pacientes/', views.lista_pacientes, name='lista_pacientes'),
    path('pacientes/<int:id>/', views.detalle_paciente, name='detalle_paciente'),
    path('pacientes/nuevo/', views.crear_paciente, name='crear_paciente'),
    path('pacientes/editar/<int:id>/', views.editar_paciente, name='editar_paciente'),
    path('pacientes/eliminar/<int:id>/', views.eliminar_paciente, name='eliminar_paciente'),
    path('citas/<int:cita_id>/historial/nuevo/', views.crear_historial, name='crear_historial'),
    path('citas/<int:cita_id>/historial/editar/', views.editar_historial, name='editar_historial'),
    path('calendario/', views.calendario_citas, name='calendario_citas'),
]
