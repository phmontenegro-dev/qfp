"""
URLs do schema PUBLIC (dominio raiz localhost).
Pagina de entrada que explica o sistema e eventualmente o admin do super-tenant.
"""
from django.contrib import admin
from django.http import HttpResponse
from django.urls import path


def landing(_request):
    return HttpResponse(
        "<h1>QFP - Quando Fica Pronto?</h1>"
        "<p>Acesse via o subdominio do seu tenant (ex.: http://technocoat.localhost:8000/).</p>",
        content_type="text/html; charset=utf-8",
    )


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", landing),
]
