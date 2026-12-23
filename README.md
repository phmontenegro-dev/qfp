# QFP - Quando Fica Pronto?

Sistema de gerenciamento de projetos, solicitações e aprovações.

**Stack:** Django 5 + HTMX + Alpine.js + PostgreSQL + django-tenants.

Este repositório está na **Fase 0 — Setup e fundamentos**. Veja `qfp_roadmap.pdf` no projeto para o plano completo.

---

## Pré-requisitos (na sua máquina)

- Python 3.12
- PostgreSQL 16 instalado nativamente (sem Docker)
- Git

### Instalar PostgreSQL

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install postgresql-16 postgresql-contrib
sudo systemctl enable --now postgresql
```

**Windows:** baixe o instalador em https://www.postgresql.org/download/windows/ e durante a instalação lembre da senha do usuário `postgres`.

### Criar usuário e banco

```bash
sudo -u postgres psql
```

No `psql`:
```sql
CREATE USER qfp WITH PASSWORD 'qfp' CREATEDB;
CREATE DATABASE qfp OWNER qfp;
\q
```

> `CREATEDB` é necessário para o `django-tenants` criar schemas por cliente.

---

## Setup do projeto

### 1. Clonar e preparar venv

```bash
git clone <seu-repo> qfp
cd qfp
python -m venv .venv
source .venv/bin/activate          # Linux/Mac
# .venv\Scripts\activate           # Windows PowerShell
pip install --upgrade pip
pip install -r requirements.txt
```

### 2. Variáveis de ambiente

```bash
cp .env.example .env
```

Edite `.env` e troque `DJANGO_SECRET_KEY` por uma chave aleatória longa. As credenciais padrão do banco (`qfp/qfp`) já batem com o que foi criado acima.

### 3. Rodar migrations (schemas shared e tenant)

```bash
python manage.py migrate_schemas --shared
```

### 4. Criar o tenant Technocoat + superusuário

```bash
python manage.py bootstrap_tenant \
    --schema technocoat \
    --nome "Technocoat" \
    --dominio technocoat.localhost \
    --admin-email admin@technocoat.local \
    --admin-senha troque-isso
```

### 5. Configurar hosts locais

Para o `django-tenants` resolver o subdomínio, adicione em `/etc/hosts` (Linux/Mac) ou `C:\Windows\System32\drivers\etc\hosts` (Windows):

```
127.0.0.1   technocoat.localhost
```

### 6. Rodar o servidor

```bash
python manage.py runserver
```

- Landing (schema public): http://localhost:8000/
- Tenant Technocoat: http://technocoat.localhost:8000/
- Login: http://technocoat.localhost:8000/login/
- Admin: http://technocoat.localhost:8000/admin/

Entre com `admin@technocoat.local` / `troque-isso`.

---

## Estrutura do projeto

```
qfp/
├── apps/
│   ├── core/           # Usuario (custom), Setor, decorators RBAC
│   ├── tenants/        # Tenant, Domain (django-tenants)
│   ├── solicitacoes/   # Fase 2
│   ├── projetos/       # Fase 3
│   ├── reunioes/       # Fase 4
│   └── indicadores/    # Fase 5
├── qfp/                # settings, urls, wsgi
├── templates/
│   ├── base.html       # layout com sidebar + topbar
│   └── core/
├── static/css/qfp.css  # paleta acinzentada, cantos vivos
├── .github/workflows/  # CI (lint + testes)
├── requirements.txt
├── manage.py
└── .env.example
```

---

## Comandos úteis

```bash
# Rodar testes
pytest

# Lint
ruff check .
ruff check . --fix

# Criar migrations
python manage.py makemigrations

# Aplicar migrations (shared e tenant)
python manage.py migrate_schemas --shared
python manage.py migrate_schemas --tenant

# Shell dentro do schema do tenant
python manage.py tenant_command shell --schema=technocoat

# Novo tenant depois
python manage.py bootstrap_tenant --schema outro_cliente --nome "Outro Cliente" --dominio outrocliente.localhost ...
```

---

## O que está pronto nesta Fase 0

- ✅ Projeto Django com `django-tenants` configurado
- ✅ Modelos `Tenant` e `Domain` no schema `public`
- ✅ Modelo `Usuario` (custom user) e `Setor` no schema do tenant
- ✅ Papéis (RBAC): USUARIO, GESTOR, GERENTE_TI, DEV, ADMIN
- ✅ Decorator `@requer_papel()` pronto para uso
- ✅ Layout base com sidebar, topbar, paleta acinzentada
- ✅ Tela de login customizada
- ✅ Dashboard placeholder
- ✅ Admin Django registrado para Tenant, Domain, Usuario, Setor
- ✅ Comando `bootstrap_tenant` para primeira empresa
- ✅ GitHub Actions com lint + testes
- ✅ Smoke tests

## Próximo passo

**Fase 1 — Autenticação e Cadastros base.** Veja `qfp_roadmap.pdf`.
