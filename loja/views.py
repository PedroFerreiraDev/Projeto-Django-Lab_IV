from django.shortcuts import render, redirect, get_object_or_404
from .models import Produto
from .forms import ProdutoForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def home(request):
    return render(request, 'loja/home.html')

def listar_produtos(request):
    produtos = Produto.objects.all().order_by('-id')
    return render(request, 'loja/produtos.html', {'produtos': produtos})

@login_required
def criar_produto(request):
    form = ProdutoForm(request.POST or None, request.FILES or None)

    if form.is_valid():
        form.save()
        messages.success(request, 'Produto CRIADO com sucesso!')
        return redirect('produtos')

    return render(request, 'loja/form.html', {'form': form})

@login_required
def editar_produto(request, id):
    produto = get_object_or_404(Produto, id=id)

    form = ProdutoForm(request.POST or None, request.FILES or None, instance=produto)

    if form.is_valid():
        form.save()
        messages.success(request, 'Produto ATUALIZADO com sucesso!')
        return redirect('produtos')

    return render(request, 'loja/form.html', {'form': form})

@login_required
def deletar_produto(request, id):
    produto = get_object_or_404(Produto, id=id)
    produto.delete()
    messages.success(request, 'Produto DELETADO com sucesso!')
    return redirect('produtos')

def detalhe_produto(request, id):
    produto = get_object_or_404(Produto, id=id)
    return render(request, 'loja/detalhe.html', {'produto': produto})

def contato(request):
    return render(request, 'loja/contato.html')
