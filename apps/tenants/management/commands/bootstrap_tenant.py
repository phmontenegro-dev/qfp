"""
Cria o tenant inicial (Technocoat por padrao) e um superusuario dentro dele.

Uso:
    python manage.py bootstrap_tenant \
        --schema technocoat \
        --nome "Technocoat" \
        --dominio technocoat.localhost \
        --admin-email admin@technocoat.local \
        --admin-senha troque-isso
"""
from django.core.management.base import BaseCommand
from django_tenants.utils import schema_context

from apps.tenants.models import Domain, Tenant


class Command(BaseCommand):
    help = "Cria o tenant inicial e um superusuario dentro dele."

    def add_arguments(self, parser):
        parser.add_argument("--schema", default="technocoat")
        parser.add_argument("--nome", default="Technocoat")
        parser.add_argument("--cnpj", default="")
        parser.add_argument("--dominio", default="technocoat.localhost")
        parser.add_argument("--admin-email", default="admin@technocoat.local")
        parser.add_argument("--admin-senha", default="admin")

    def handle(self, *args, **opts):
        schema = opts["schema"]
        nome = opts["nome"]
        dominio = opts["dominio"]

        tenant, created = Tenant.objects.get_or_create(
            schema_name=schema,
            defaults={"nome": nome, "cnpj": opts["cnpj"], "ativo": True},
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f"Tenant criado: {tenant}"))
        else:
            self.stdout.write(self.style.WARNING(f"Tenant ja existia: {tenant}"))

        _, d_created = Domain.objects.get_or_create(
            domain=dominio,
            defaults={"tenant": tenant, "is_primary": True},
        )
        if d_created:
            self.stdout.write(self.style.SUCCESS(f"Dominio criado: {dominio}"))
        else:
            self.stdout.write(self.style.WARNING(f"Dominio ja existia: {dominio}"))

        # Cria superusuario DENTRO do schema do tenant
        from apps.core.models import Papel, Usuario

        with schema_context(schema):
            email = opts["admin_email"]
            if Usuario.objects.filter(email=email).exists():
                self.stdout.write(self.style.WARNING(f"Admin ja existe: {email}"))
            else:
                Usuario.objects.create_superuser(
                    username=email,
                    email=email,
                    password=opts["admin_senha"],
                    first_name="Admin",
                    last_name=nome,
                    papel=Papel.ADMIN,
                )
                self.stdout.write(self.style.SUCCESS(f"Superusuario criado: {email}"))

        self.stdout.write("")
        self.stdout.write(self.style.SUCCESS("Pronto. Acesse:"))
        self.stdout.write(f"  http://{dominio}:8000/")
