
from . import views
from django.contrib.auth import views as auth_views
from django.urls import path

urlpatterns = [
    path("accounts/login/", auth_views.LoginView.as_view(template_name="registration/login.html"), name="login"),
    path("accounts/logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("", views.lista_citas, name="lista"),
    path("nuevo/", views.crear_cita, name="crear"),
    path("editar/<int:id>/", views.editar_cita, name="editar"),
    path("eliminar/<int:id>/", views.eliminar_cita, name="eliminar"),
]
