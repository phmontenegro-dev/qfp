"""
URLs do schema de TENANT (cada empresa cliente).
Acessadas via <schema>.localhost (ex.: technocoat.localhost).
"""
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),

    # Autenticacao
    path("login/", auth_views.LoginView.as_view(template_name="core/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),

    # Reset de senha (4 telas)
    path(
        "senha/reset/",
        auth_views.PasswordResetView.as_view(
            template_name="core/password_reset.html",
            email_template_name="core/password_reset_email.html",
            subject_template_name="core/password_reset_subject.txt",
            success_url="/senha/reset/enviado/",
        ),
        name="password_reset",
    ),
    path(
        "senha/reset/enviado/",
        auth_views.PasswordResetDoneView.as_view(template_name="core/password_reset_done.html"),
        name="password_reset_done",
    ),
    path(
        "senha/reset/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="core/password_reset_confirm.html",
            success_url="/senha/reset/concluido/",
        ),
        name="password_reset_confirm",
    ),
    path(
        "senha/reset/concluido/",
        auth_views.PasswordResetCompleteView.as_view(
            template_name="core/password_reset_complete.html"
        ),
        name="password_reset_complete",
    ),

    # Core (dashboard, perfil, admin de usuarios/setores)
    path("", include("apps.core.urls")),
]
