from django import forms
from django.forms import ModelForm, NumberInput
from .models import Saidas


class SaidaForm(ModelForm):
    class Meta:
        model = Saidas
        fields = ['produto', 'quantidade']
        widgets = {
            'quantidade': NumberInput(attrs={
                'class': 'input',
                'min': '1',
                'step': '1',
            }),
        }

    def clean(self):
        cleaned_data = super().clean()
        produto = cleaned_data.get('produto')
        quantidade = cleaned_data.get('quantidade')

        if produto and quantidade:
            if quantidade <= 0:
                raise forms.ValidationError('A quantidade deve ser maior que zero.')

            if quantidade > produto.quantidade:
                raise forms.ValidationError(
                    f'Quantidade insuficiente no estoque. '
                    f'Disponível: {produto.quantidade} unidade(s).'
                )

        return cleaned_data
