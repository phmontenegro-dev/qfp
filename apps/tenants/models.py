"""
Tenant e Domain do django-tenants.
Vivem no schema 'public' e governam o roteamento por empresa cliente.
"""
from django.db import models
from django_tenants.models import DomainMixin, TenantMixin


class Tenant(TenantMixin):
    """Uma empresa cliente do QFP."""

    nome = models.CharField("Nome / razao social", max_length=120)
    cnpj = models.CharField("CNPJ", max_length=18, blank=True)
    ativo = models.BooleanField("Ativo", default=True)

    # Criado on signup: se True, cria o schema automaticamente
    auto_create_schema = True

    class Meta:
        verbose_name = "Tenant"
        verbose_name_plural = "Tenants"

    def __str__(self) -> str:
        return f"{self.nome} ({self.schema_name})"


class Domain(DomainMixin):
    """Dominio/subdominio pelo qual um Tenant eh acessado."""

    class Meta:
        verbose_name = "Dominio"
        verbose_name_plural = "Dominios"
