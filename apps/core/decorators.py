"""
Decorators de controle de acesso por papel (RBAC).
"""
from functools import wraps

from django.core.exceptions import PermissionDenied


def requer_papel(*papeis):
    """
    Permite acesso a view apenas para usuarios com um dos papeis listados.

    Uso:
        @requer_papel("GESTOR", "GERENTE_TI")
        def minha_view(request):
            ...
    """

    def decorator(view):
        @wraps(view)
        def _wrapped(request, *args, **kwargs):
            user = request.user
            if not user.is_authenticated:
                raise PermissionDenied
            if user.is_superuser or user.papel in papeis:
                return view(request, *args, **kwargs)
            raise PermissionDenied

        return _wrapped

    return decorator
