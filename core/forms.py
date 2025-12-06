from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Submit
from .models import Equipamento, Manutencao

class EquipamentoForm(forms.ModelForm):
    class Meta: model=Equipamento; fields=['nome','codigo','descricao']
    def __init__(self,*a,**k):
        super().__init__(*a,**k); self.helper=FormHelper(); self.helper.add_input(Submit('submit','Salvar'))

class ManutencaoForm(forms.ModelForm):
    class Meta:
        model = Manutencao
        fields = ['equipamento', 'data_manutencao', 'descricao']
        widgets = {
            'data_manutencao': forms.DateInput(attrs={'type': 'date'}),
        }
