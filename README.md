# Sistema de citas médicas

Aplicación web académica desarrollada con **Python, Django y SQLite** para gestionar citas médicas. Proyecto de Angel Gabriel Reyes Huayta, estudiante de Ingeniería de Sistemas en la Universidad San Ignacio de Loyola.

## Funcionalidades

- Inicio de sesión obligatorio para el listado y las acciones de citas.
- Acceso por rol: el personal con permiso de Django gestiona todas las citas; cada doctor vinculado a una cuenta solo ve y gestiona las suyas.
- Registro, edición y eliminación de citas con confirmación.
- Asociación de cada cita con un doctor y un paciente.
- Fecha, hora de inicio y duración de 15, 30, 45 o 60 minutos.
- Prevención de cruces de horario para el mismo doctor; las citas canceladas no bloquean horarios.
- Filtros por fecha, doctor y estado.
- Validación de fechas: deben ser posteriores al día actual.
- Administración de doctores y citas desde Django Admin.
- Datos ficticios de demostración y pruebas automatizadas.

## Tecnologías

| Componente | Tecnología |
| --- | --- |
| Lenguaje | Python 3.12 o superior |
| Framework | Django 6.0.4 |
| Base de datos | SQLite |
| Interfaz | Plantillas de Django, HTML y CSS |

## Ejecutar en Windows (PowerShell)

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

Abre **http://127.0.0.1:8000/accounts/login/** e inicia sesión con la cuenta que creaste. El comando `seed_demo` crea un doctor y una cita con paciente ficticio; no incluye información de personas reales.

### Configurar acceso de un doctor

Desde **http://127.0.0.1:8000/admin/**, el personal administrador puede crear usuarios y doctores. Para habilitar una cuenta de doctor, vincúlala en el campo **Usuario** del doctor. Esa cuenta solo podrá consultar y gestionar las citas de ese doctor. Las demás cuentas autenticadas no reciben acceso automáticamente.

En Linux/macOS, crea el entorno con `python3 -m venv .venv` y usa `.venv/bin/python` en lugar del ejecutable de Windows.

## Comprobaciones

```powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py test
```

Las pruebas cubren autenticación, permisos por doctor, filtros, cruces de horario, fechas inválidas y el flujo de creación, edición y eliminación.

## Estructura

```text
clinica/           Configuración y rutas del proyecto
citas/             Modelos, formularios, vistas y rutas de citas
  migrations/      Esquema de la base de datos
  templates/       Interfaz web
  management/      Comando de datos de demostración
manage.py          Herramientas de administración de Django
requirements.txt   Dependencias
```

## Alcance y próximos pasos

Es un prototipo académico para ejecución local. Los pacientes no tienen cuentas ni acceso propio, y el nombre del paciente se registra como texto. La validación de cruces se realiza en la aplicación; un sistema con alta concurrencia necesitaría una garantía adicional en la base de datos. No uses datos médicos reales ni despliegues la aplicación sin una revisión de seguridad, privacidad y operación.

La clave original de desarrollo y la base de datos local se excluyeron de esta publicación. La aplicación genera una clave temporal si no se define `DJANGO_SECRET_KEY`; esto puede invalidar sesiones al reiniciar. Para conservarlas, define una clave propia mediante esa variable de entorno. La depuración está habilitada por defecto para uso local; `DJANGO_DEBUG=0` la desactiva y `DJANGO_ALLOWED_HOSTS` permite indicar hosts separados por comas. El proyecto requiere configuración adicional antes de cualquier despliegue.

## Sobre esta versión

Parte del proyecto académico PC01. Se organizaron las vistas, se añadieron acceso con sesión y permisos por doctor, filtros, horarios y validación de cruces, y se ampliaron la documentación y las pruebas.
