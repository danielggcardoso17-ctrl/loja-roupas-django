from django.conf import settings
from django.shortcuts import get_object_or_404, render

from .models import Produto

ORDEM_TAMANHOS = ['P', 'M', 'G', 'GG']


def vitrine(request):
    produtos = list(
        Produto.objects.filter(disponivel=True, variacoes__estoque__gt=0)
        .distinct()
        .prefetch_related('variacoes')
    )
    for item in produtos:
        tamanhos_com_estoque = {v.tamanho for v in item.variacoes.all() if v.estoque > 0}
        item.tamanhos_disponiveis = [t for t in ORDEM_TAMANHOS if t in tamanhos_com_estoque]

    return render(
        request,
        'loja/vitrine.html',
        {
            'produtos': produtos,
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
