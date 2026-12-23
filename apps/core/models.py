"""
Core: Usuario (custom user model) e Setor.
Vive no schema do tenant.
"""
import uuid

from django.contrib.auth.models import AbstractUser
from django.db import models


class Papel(models.TextChoices):
    USUARIO = "USUARIO", "Usuario comum"
    GESTOR = "GESTOR", "Gestor / Supervisor"
    GERENTE_TI = "GERENTE_TI", "Gerente de TI"
    DEV = "DEV", "Desenvolvedor"
    ADMIN = "ADMIN", "Administrador do sistema"


class Setor(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nome = models.CharField("Nome", max_length=80, unique=True)
    gestor = models.ForeignKey(
        "core.Usuario",
        on_delete=models.PROTECT,
        related_name="setores_gerenciados",
        null=True,
        blank=True,
        verbose_name="Gestor direto",
    )

    class Meta:
        verbose_name = "Setor"
        verbose_name_plural = "Setores"
        ordering = ("nome",)

    def __str__(self) -> str:
        return self.nome


class Usuario(AbstractUser):
    """
    Usuario do QFP. Herda de AbstractUser e adiciona papel e setor.
    O email eh a chave de login.
    """

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField("E-mail", unique=True)
    papel = models.CharField(
        "Papel",
        max_length=16,
        choices=Papel.choices,
        default=Papel.USUARIO,
    )
    setor = models.ForeignKey(
        Setor,
        on_delete=models.PROTECT,
        related_name="usuarios",
        null=True,
        blank=True,
        verbose_name="Setor",
    )

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    class Meta:
        verbose_name = "Usuario"
        verbose_name_plural = "Usuarios"
        ordering = ("first_name", "last_name")

    def __str__(self) -> str:
        return self.get_full_name() or self.email

    @property
    def eh_gestor(self) -> bool:
        return self.papel == Papel.GESTOR

    @property
    def eh_gerente_ti(self) -> bool:
        return self.papel == Papel.GERENTE_TI

    @property
    def eh_dev(self) -> bool:
        return self.papel == Papel.DEV

    @property
    def eh_admin(self) -> bool:
        return self.papel == Papel.ADMIN or self.is_superuser
