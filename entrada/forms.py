from django.forms import ModelForm, NumberInput, TextInput, Select
from .models import Entradas

class EntradaForm(ModelForm):
    class Meta:
        model = Entradas
        fields = ['produto', 'preco', 'quantidade']
        widgets = { 
            'preco': NumberInput(attrs={
                'class': 'input',
                'min': '0',
                'step': '0.01',
            }),
            'quantidade': NumberInput(attrs={
                'class': 'input',
                'min': '0',
                'step': '1',

            }),
        }
        
        
        