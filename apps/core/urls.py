"""URLs do app core: dashboard, perfil, admin de usuarios e setores."""
from django.urls import path

from . import views

app_name = "core"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("perfil/", views.perfil, name="perfil"),

    # Setores
    path("setores/", views.SetorListView.as_view(), name="setor_list"),
    path("setores/novo/", views.SetorCreateView.as_view(), name="setor_create"),
    path("setores/<uuid:pk>/editar/", views.SetorUpdateView.as_view(), name="setor_update"),
    path("setores/<uuid:pk>/excluir/", views.SetorDeleteView.as_view(), name="setor_delete"),

    # Usuarios
    path("usuarios/", views.UsuarioListView.as_view(), name="usuario_list"),
    path("usuarios/novo/", views.UsuarioCreateView.as_view(), name="usuario_create"),
    path("usuarios/<uuid:pk>/editar/", views.UsuarioUpdateView.as_view(), name="usuario_update"),
    path("usuarios/<uuid:pk>/excluir/", views.UsuarioDeleteView.as_view(), name="usuario_delete"),
]
