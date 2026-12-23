"""Forms do QFP core."""
from django import forms
from django.contrib.auth.forms import PasswordChangeForm, UserCreationForm

from .models import Papel, Setor, Usuario


class SetorForm(forms.ModelForm):
    class Meta:
        model = Setor
        fields = ["nome", "gestor"]
        widgets = {
            "nome": forms.TextInput(attrs={"placeholder": "Ex.: Logistica, Producao, Qualidade"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Apenas usuarios com papel GESTOR podem ser gestores de setor
        self.fields["gestor"].queryset = Usuario.objects.filter(
            papel__in=[Papel.GESTOR, Papel.ADMIN], is_active=True
        ).order_by("first_name", "last_name")
        self.fields["gestor"].empty_label = "nenhum"


class UsuarioCreateForm(UserCreationForm):
    """Criacao de usuario: admin define papel, setor e senha inicial."""

    class Meta:
        model = Usuario
        fields = ("username", "email", "first_name", "last_name", "papel", "setor")
        widgets = {
            "username": forms.TextInput(attrs={"placeholder": "login (ex.: pedro.silva)"}),
            "email": forms.EmailInput(attrs={"placeholder": "nome@technocoat.com.br"}),
        }


class UsuarioUpdateForm(forms.ModelForm):
    """Edicao de usuario sem mexer em senha."""

    class Meta:
        model = Usuario
        fields = ("username", "email", "first_name", "last_name", "papel", "setor", "is_active")


class PerfilForm(forms.ModelForm):
    """Usuario edita apenas seus proprios dados pessoais."""

    class Meta:
        model = Usuario
        fields = ("first_name", "last_name", "email")


class QFPPasswordChangeForm(PasswordChangeForm):
    """Alias para manter nome consistente com o restante do projeto."""

    pass
