from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Setor, Usuario


@admin.register(Setor)
class SetorAdmin(admin.ModelAdmin):
    list_display = ("nome", "gestor")
    search_fields = ("nome",)


@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("QFP", {"fields": ("papel", "setor")}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("QFP", {"fields": ("email", "papel", "setor")}),
    )
    list_display = ("email", "first_name", "last_name", "papel", "setor", "is_active")
    list_filter = ("papel", "setor", "is_active")
    search_fields = ("email", "first_name", "last_name")
    ordering = ("email",)
