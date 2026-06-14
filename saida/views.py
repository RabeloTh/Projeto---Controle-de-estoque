from django.shortcuts import render, redirect, get_object_or_404
from .models import Saidas
from .forms import SaidaForm


def list_saida(request):
    saidas = Saidas.objects.all()
    template_name = 'list_saida.html'
    context = {'saidas': saidas}
    return render(request, template_name, context)


def new_saida(request):
    if request.method == 'POST':
        form = SaidaForm(request.POST)
        if form.is_valid():
            produto = form.cleaned_data['produto']
            quantidade = form.cleaned_data['quantidade']

            # Debita a quantidade do estoque do produto
            produto.quantidade -= quantidade
            produto.save()

            form.save()
            return redirect('saida:list_saida')
    else:
        form = SaidaForm()

    return render(request, 'form_saida.html', {'form': form})


def update_saida(request, pk):
    saida = get_object_or_404(Saidas, pk=pk)
    quantidade_antiga = saida.quantidade

    if request.method == 'POST':
        form = SaidaForm(request.POST, instance=saida)
        if form.is_valid():
            produto = form.cleaned_data['produto']
            quantidade_nova = form.cleaned_data['quantidade']

            # Devolve a quantidade antiga e debita a nova
            produto.quantidade = produto.quantidade + quantidade_antiga - quantidade_nova
            produto.save()

            form.save()
            return redirect('saida:list_saida')
    else:
        form = SaidaForm(instance=saida)

    return render(request, 'form_saida.html', {'form': form, 'pk': pk})


def delete_saida(request, pk):
    saida = get_object_or_404(Saidas, pk=pk)

    # Devolve a quantidade ao estoque ao cancelar a saída
    saida.produto.quantidade += saida.quantidade
    saida.produto.save()

    saida.delete()
    return redirect('saida:list_saida')
