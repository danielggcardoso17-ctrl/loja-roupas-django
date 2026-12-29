from django.conf import settings
from django.db.models import Q
from django.shortcuts import get_object_or_404, render

from .models import Produto

ORDEM_TAMANHOS = ['P', 'M', 'G', 'GG']


def vitrine(request):
    busca = request.GET.get('q', '').strip()
    categoria_atual = request.GET.get('categoria', '').strip()

    categorias_validas = {valor for valor, _ in Produto.CATEGORIA_CHOICES}
    if categoria_atual not in categorias_validas:
        categoria_atual = ''

    produtos_qs = Produto.objects.filter(
        disponivel=True,
        variacoes__estoque__gt=0,
    )

    if categoria_atual:
        produtos_qs = produtos_qs.filter(categoria=categoria_atual)

    if busca:
        produtos_qs = produtos_qs.filter(
            Q(nome__icontains=busca)
            | Q(descricao__icontains=busca)
            | Q(categoria__icontains=busca)
            | Q(variacoes__cor__icontains=busca)
        )

    produtos = list(produtos_qs.distinct().prefetch_related('variacoes'))

    for item in produtos:
        tamanhos_com_estoque = {v.tamanho for v in item.variacoes.all() if v.estoque > 0}
        item.tamanhos_disponiveis = [t for t in ORDEM_TAMANHOS if t in tamanhos_com_estoque]

    return render(
        request,
        'loja/vitrine.html',
        {
            'produtos': produtos,
            'busca': busca,
            'categoria_atual': categoria_atual,
            'categorias': Produto.CATEGORIA_CHOICES,
            'whatsapp_numero': settings.WHATSAPP_NUMERO,
        },
    )


def produto(request, id):
    item = get_object_or_404(Produto, id=id, disponivel=True)
    variacoes = list(item.variacoes.all())

    variacoes_dados = [
        {
            'tamanho': v.tamanho,
            'cor': v.cor,
            'estoque': v.estoque,
        }
        for v in variacoes
    ]
    tamanhos_existentes = {v.tamanho for v in variacoes}
    tamanhos = [t for t in ORDEM_TAMANHOS if t in tamanhos_existentes]
    cores = list(dict.fromkeys(v.cor for v in variacoes))
    produto_dados = {
        'nome': item.nome,
        'preco': f'{item.preco:.2f}'.replace('.', ','),
        'whatsapp_numero': settings.WHATSAPP_NUMERO,
    }

    return render(
        request,
        'loja/produto.html',
        {
            'produto': item,
            'tamanhos': tamanhos,
            'cores': cores,
            'variacoes_dados': variacoes_dados,
            'produto_dados': produto_dados,
            'whatsapp_numero': settings.WHATSAPP_NUMERO,
        },
    )
