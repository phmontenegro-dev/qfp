"""
Testes do app core.

Focam no decorator @requer_papel e na configuracao basica do projeto,
sem depender do banco. Testes end-to-end de views (que precisam de
tenant real) ficam para quando configurarmos o pytest-django com
django-tenants na Fase 6.
"""
import pytest
from django.contrib.auth.models import AnonymousUser
from django.core.exceptions import PermissionDenied
from django.http import HttpResponse
from django.test import RequestFactory

from apps.core.decorators import requer_papel
from apps.core.models import Papel


# =============================================================================
# Sanity checks de configuracao
# =============================================================================
def test_papel_choices():
    assert Papel.USUARIO == "USUARIO"
    assert Papel.ADMIN == "ADMIN"
    assert ("ADMIN", "Administrador do sistema") in Papel.choices


def test_settings_minimamente_configurado(settings):
    assert "apps.tenants" in settings.SHARED_APPS
    assert "apps.core" in settings.TENANT_APPS
    assert settings.AUTH_USER_MODEL == "core.Usuario"
    assert settings.TENANT_MODEL == "tenants.Tenant"


def test_importa_models():
    from apps.core.models import Setor, Usuario  # noqa: F401
    from apps.tenants.models import Domain, Tenant  # noqa: F401


# =============================================================================
# Decorator @requer_papel usando RequestFactory (sem banco)
# =============================================================================
class _FakeUser:
    """Usuario minimamente compativel com o decorator, para testes sem DB."""

    def __init__(self, papel=None, authenticated=True, is_superuser=False):
        self.papel = papel
        self.is_superuser = is_superuser
        self._auth = authenticated

    @property
    def is_authenticated(self) -> bool:
        return self._auth


def _dummy_view(request):
    return HttpResponse("ok")


def test_decorator_libera_papel_correto():
    view = requer_papel(Papel.ADMIN)(_dummy_view)
    req = RequestFactory().get("/")
    req.user = _FakeUser(papel=Papel.ADMIN)
    resp = view(req)
    assert resp.status_code == 200


def test_decorator_libera_superuser_mesmo_sem_papel_certo():
    view = requer_papel(Papel.ADMIN)(_dummy_view)
    req = RequestFactory().get("/")
    req.user = _FakeUser(papel=Papel.USUARIO, is_superuser=True)
    resp = view(req)
    assert resp.status_code == 200


def test_decorator_bloqueia_papel_errado():
    view = requer_papel(Papel.ADMIN)(_dummy_view)
    req = RequestFactory().get("/")
    req.user = _FakeUser(papel=Papel.USUARIO)
    with pytest.raises(PermissionDenied):
        view(req)


def test_decorator_bloqueia_anonimo():
    view = requer_papel(Papel.ADMIN)(_dummy_view)
    req = RequestFactory().get("/")
    req.user = AnonymousUser()
    with pytest.raises(PermissionDenied):
        view(req)


def test_decorator_aceita_varios_papeis():
    view = requer_papel(Papel.ADMIN, Papel.GESTOR, Papel.DEV)(_dummy_view)
    req = RequestFactory().get("/")
    req.user = _FakeUser(papel=Papel.GESTOR)
    resp = view(req)
    assert resp.status_code == 200


def test_decorator_nega_papel_fora_da_lista():
    view = requer_papel(Papel.ADMIN, Papel.GESTOR)(_dummy_view)
    req = RequestFactory().get("/")
    req.user = _FakeUser(papel=Papel.DEV)
    with pytest.raises(PermissionDenied):
        view(req)
