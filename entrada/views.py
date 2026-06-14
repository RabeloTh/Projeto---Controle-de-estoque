from django.shortcuts import render, redirect, get_object_or_404
from .models import Entradas
from .forms import EntradaForm

def list_entrada(request):
    entradas = Entradas.objects.all()
    template_name = 'list_entrada.html'
    context = {'entradas': entradas}
    return render(request, template_name, context)

def new_entrada(request): 
    if request.method == 'POST': 
        form = EntradaForm(request.POST) 
        if form.is_valid(): 
            form.save(commit=False) 
            # Sua lógica de negócio
            form.cleaned_data['produto'].quantidade += form.cleaned_data['quantidade']
            form.cleaned_data['produto'].preco = form.cleaned_data['preco'] 
            form.cleaned_data['produto'].save_base() 
            form.save() 
            return redirect('entrada:list_entrada') 
    else: 
        form = EntradaForm() 
    
    # Aqui deve ser o nome EXATO do arquivo .html que você criou
    return render(request, 'form_entrada.html', {'form': form}) 


def update_entrada(request, pk): 
    entrada = get_object_or_404(Entradas, pk=pk) 
    quantidade_antiga = entrada.quantidade 
    
    if request.method == 'POST':
        # return redirect('entrada:list_entrada') 
        form = EntradaForm(request.POST, instance=entrada) 
        if form.is_valid(): 
            form.save(commit=False) 
            form.cleaned_data['produto'].quantidade = (
                form.cleaned_data['produto'].quantidade - 
                quantidade_antiga + 
                form.cleaned_data['quantidade']
            )
            form.cleaned_data['produto'].save_base() 
            form.save() 
            return redirect('entrada:list_entrada') 
    else: 
        form = EntradaForm(instance=entrada) 
        
    return render(request, 'form_entrada.html', {'form': form, 'pk': pk})

def delete_entrada(request, pk): 
    entrada = get_object_or_404(Entradas, pk=pk) 
    entrada.produto.quantidade -= entrada.quantidade 
    entrada.produto.save() 
    entrada.delete() 
    return redirect('entrada:list_entrada')