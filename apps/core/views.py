"""Views do app core: dashboard, perfil e CRUDs de Usuario/Setor com visual QFP."""
from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import (
    PerfilForm,
    QFPPasswordChangeForm,
    SetorForm,
    UsuarioCreateForm,
    UsuarioUpdateForm,
)
from .models import Papel, Setor, Usuario


# =============================================================================
# Dashboard e perfil
# =============================================================================
@login_required
def dashboard(request):
    """Dashboard inicial (placeholder ate a Fase 5 ligar os indicadores)."""
    contexto = {
        "cards": [
            {"titulo": "Solicitacoes abertas", "valor": "-", "sub": "em breve"},
            {"titulo": "Projetos ativos", "valor": "-", "sub": "em breve"},
            {"titulo": "Reunioes hoje", "valor": "-", "sub": "em breve"},
            {"titulo": "SLA medio (dias)", "valor": "-", "sub": "em breve"},
        ],
        "totais": {
            "setores": Setor.objects.count(),
            "usuarios_ativos": Usuario.objects.filter(is_active=True).count(),
        },
    }
    return render(request, "core/dashboard.html", contexto)


@login_required
def perfil(request):
    """Tela de edicao dos dados pessoais + troca de senha."""
    if request.method == "POST":
        acao = request.POST.get("acao")
        if acao == "dados":
            form = PerfilForm(request.POST, instance=request.user)
            senha_form = QFPPasswordChangeForm(request.user)
            if form.is_valid():
                form.save()
                messages.success(request, "Dados pessoais atualizados.")
                return redirect("core:perfil")
        elif acao == "senha":
            form = PerfilForm(instance=request.user)
            senha_form = QFPPasswordChangeForm(request.user, request.POST)
            if senha_form.is_valid():
                user = senha_form.save()
                update_session_auth_hash(request, user)  # manter logado apos trocar
                messages.success(request, "Senha alterada com sucesso.")
                return redirect("core:perfil")
        else:
            form = PerfilForm(instance=request.user)
            senha_form = QFPPasswordChangeForm(request.user)
    else:
        form = PerfilForm(instance=request.user)
        senha_form = QFPPasswordChangeForm(request.user)

    return render(
        request,
        "core/perfil.html",
        {"form": form, "senha_form": senha_form},
    )


# =============================================================================
# Mixin de permissao: so ADMIN gerencia usuarios e setores
# =============================================================================
class AdminRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    """Exige que o usuario tenha papel ADMIN (ou seja superuser)."""

    def test_func(self) -> bool:
        u = self.request.user
        return u.is_authenticated and (u.is_superuser or u.papel == Papel.ADMIN)

    def handle_no_permission(self):
        if self.request.user.is_authenticated:
            messages.error(self.request, "Voce nao tem permissao para acessar essa area.")
            return redirect("core:dashboard")
        return super().handle_no_permission()


# =============================================================================
# CRUD de Setor
# =============================================================================
class SetorListView(AdminRequiredMixin, ListView):
    model = Setor
    template_name = "core/setor_list.html"
    context_object_name = "setores"
    paginate_by = 25

    def get_queryset(self):
        qs = super().get_queryset().select_related("gestor").order_by("nome")
        q = self.request.GET.get("q", "").strip()
        if q:
            qs = qs.filter(nome__icontains=q)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["q"] = self.request.GET.get("q", "")
        return ctx


class SetorCreateView(AdminRequiredMixin, CreateView):
    model = Setor
    form_class = SetorForm
    template_name = "core/setor_form.html"
    success_url = reverse_lazy("core:setor_list")

    def form_valid(self, form):
        messages.success(self.request, f"Setor '{form.instance.nome}' criado.")
        return super().form_valid(form)


class SetorUpdateView(AdminRequiredMixin, UpdateView):
    model = Setor
    form_class = SetorForm
    template_name = "core/setor_form.html"
    success_url = reverse_lazy("core:setor_list")

    def form_valid(self, form):
        messages.success(self.request, f"Setor '{form.instance.nome}' atualizado.")
        return super().form_valid(form)


class SetorDeleteView(AdminRequiredMixin, DeleteView):
    model = Setor
    template_name = "core/setor_confirm_delete.html"
    success_url = reverse_lazy("core:setor_list")

    def form_valid(self, form):
        messages.success(self.request, f"Setor '{self.object.nome}' excluido.")
        return super().form_valid(form)


# =============================================================================
# CRUD de Usuario
# =============================================================================
class UsuarioListView(AdminRequiredMixin, ListView):
    model = Usuario
    template_name = "core/usuario_list.html"
    context_object_name = "usuarios"
    paginate_by = 25

    def get_queryset(self):
        qs = super().get_queryset().select_related("setor").order_by("first_name", "last_name")
        q = self.request.GET.get("q", "").strip()
        papel = self.request.GET.get("papel", "").strip()
        if q:
            qs = qs.filter(
                first_name__icontains=q
            ) | qs.filter(last_name__icontains=q) | qs.filter(email__icontains=q)
        if papel:
            qs = qs.filter(papel=papel)
        return qs.distinct()

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["q"] = self.request.GET.get("q", "")
        ctx["papel"] = self.request.GET.get("papel", "")
        ctx["papeis"] = Papel.choices
        return ctx


class UsuarioCreateView(AdminRequiredMixin, CreateView):
    model = Usuario
    form_class = UsuarioCreateForm
    template_name = "core/usuario_form.html"
    success_url = reverse_lazy("core:usuario_list")

    def form_valid(self, form):
        messages.success(self.request, f"Usuario '{form.instance.email}' criado.")
        return super().form_valid(form)


class UsuarioUpdateView(AdminRequiredMixin, UpdateView):
    model = Usuario
    form_class = UsuarioUpdateForm
    template_name = "core/usuario_form.html"
    success_url = reverse_lazy("core:usuario_list")

    def form_valid(self, form):
        messages.success(self.request, f"Usuario '{form.instance.email}' atualizado.")
        return super().form_valid(form)


class UsuarioDeleteView(AdminRequiredMixin, DeleteView):
    model = Usuario
    template_name = "core/usuario_confirm_delete.html"
    success_url = reverse_lazy("core:usuario_list")

    def form_valid(self, form):
        if self.object == self.request.user:
            messages.error(self.request, "Voce nao pode excluir sua propria conta.")
            return redirect("core:usuario_list")
        messages.success(self.request, f"Usuario '{self.object.email}' excluido.")
        return super().form_valid(form)
