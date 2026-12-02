# Clínica Salud+ · Sistema de citas médicas

Proyecto académico de **Angel Gabriel Reyes Huayta**, estudiante de Ingeniería de Sistemas en la Universidad San Ignacio de Loyola. Aplicación web con Python, Django y SQLite para gestionar médicos, pacientes y citas desde una interfaz en español.

## Funcionalidades

- Inicio de sesión para acceder al sistema.
- Panel principal con cantidades de médicos, pacientes y citas, estados y próximas atenciones.
- Registro, consulta, edición y eliminación de médicos y pacientes.
- Gestión de citas con paciente, médico, fecha, hora y estado.
- Calendario mensual de citas.
- Búsqueda por paciente y filtros por médico, fecha y estado.
- Historial clínico asociado a una cita: diagnóstico, tratamiento y observaciones. Al registrarlo, la cita pasa a atendida.
- Fechas de hoy o futuras; se rechazan fechas pasadas.
- Horario de atención de 08:00 a 18:00, en intervalos de 30 minutos.
- Restricción de citas repetidas para el mismo médico, fecha y hora.
- Protección contra la eliminación de médicos o pacientes que tienen citas relacionadas.
- Administración adicional desde Django Admin.

## Tecnologías

Python 3.12 o superior, Django 6.0, SQLite, plantillas Django, HTML, CSS, Bootstrap 5.3.3 y Bootstrap Icons. Bootstrap e iconos se cargan desde una CDN y requieren internet para mostrarse completos.

## Ejecutar en Windows

Desde PowerShell, usando una carpeta nueva:

```powershell
git clone https://github.com/AngelRH05/sistema-citas-medicas-django.git
cd sistema-citas-medicas-django
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_demo
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py runserver
```

Abre **http://127.0.0.1:8000/** e ingresa con tu usuario. El comando `seed_demo` añade un médico, un paciente y una cita ficticios; no crea cuentas ni contraseñas. También puedes registrar tus propios datos de prueba desde las pantallas de Médicos y Pacientes antes de crear una cita. Django Admin está en **http://127.0.0.1:8000/admin/**.

Si descargaste la versión anterior del repositorio, usa una carpeta nueva: cambió el esquema de migraciones. Conserva cualquier base anterior como respaldo; esta publicación no incluye una conversión entre versiones.

## Comprobaciones

```powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py test
```

Se incluyen pruebas de fechas pasadas, reservas repetidas y datos ficticios de demostración.

## Estructura

```text
clinica/                 Configuración y rutas generales
citas/
  models.py              Paciente, Doctor, Cita e HistorialClinico
  forms.py               Formularios y validaciones
  views.py               Operaciones, búsquedas, panel y calendario
  templates/             Pantallas del sistema
  static/                Diseño e imágenes de Clínica Salud+
  migrations/            Esquema de la base de datos
  templatetags/          Ayudas para mostrar el calendario
manage.py                Administración de Django
requirements.txt         Dependencias
```

## Alcance

Prototipo académico para ejecución local, no un sistema clínico listo para producción. Los usuarios autenticados acceden a las funciones del sistema; esta versión no implementa permisos distintos por médico ni cuentas de pacientes. Utiliza únicamente datos ficticios en demostraciones.

La base de datos, las contraseñas, las claves locales y el entorno virtual quedan fuera del repositorio. Las migraciones crean una base vacía. La clave de desarrollo se genera al iniciar si no defines `DJANGO_SECRET_KEY`; puede invalidar sesiones al reiniciar. Antes de desplegar se requiere revisar seguridad, permisos, privacidad, respaldos y configuración. `DJANGO_DEBUG` y `DJANGO_ALLOWED_HOSTS` permiten ajustar la configuración mediante variables de entorno.

## Sobre esta versión

Esta publicación corresponde a la versión local de **Clínica Salud+** elegida por el autor, con médicos, pacientes, calendario e historial clínico. Sustituye en la rama principal a la copia básica publicada anteriormente; el historial de Git conserva esa versión. Se utilizó asistencia de Codex para preparar la publicación, documentar su ejecución y añadir datos ficticios de demostración.
