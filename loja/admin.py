from django.contrib import admin

from .models import Produto, Variacao


class VariacaoInline(admin.TabularInline):
    model = Variacao
    extra = 1
    fields = ('tamanho', 'cor', 'estoque')


class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'categoria', 'preco', 'disponivel', 'criado_em')
    list_filter = ('categoria', 'disponivel')
    search_fields = ('nome', 'descricao', 'categoria')
    readonly_fields = ('criado_em',)
    inlines = [VariacaoInline]


admin.site.register(Produto, ProdutoAdmin)
