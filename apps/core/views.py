from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def dashboard(request):
    """Dashboard inicial do QFP (placeholder da Fase 0)."""
    contexto = {
        "cards": [
            {"titulo": "Solicitacoes abertas", "valor": "—", "sub": "em breve"},
            {"titulo": "Projetos ativos", "valor": "—", "sub": "em breve"},
            {"titulo": "Reunioes hoje", "valor": "—", "sub": "em breve"},
            {"titulo": "SLA medio (dias)", "valor": "—", "sub": "em breve"},
        ],
    }
    return render(request, "core/dashboard.html", contexto)
