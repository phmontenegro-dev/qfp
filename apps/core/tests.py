"""
Smoke tests da Fase 0.
"""
import pytest


@pytest.mark.django_db
def test_importa_models():
    from apps.core.models import Papel, Setor, Usuario  # noqa: F401
    from apps.tenants.models import Domain, Tenant  # noqa: F401

    assert Papel.USUARIO == "USUARIO"


def test_settings_minimamente_configurado(settings):
    assert "apps.tenants" in settings.SHARED_APPS
    assert "apps.core" in settings.TENANT_APPS
    assert settings.AUTH_USER_MODEL == "core.Usuario"
    assert settings.TENANT_MODEL == "tenants.Tenant"
