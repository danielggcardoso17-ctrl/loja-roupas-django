from django.contrib import admin

from .models import Produto, Variacao


class VariacaoInline(admin.TabularInline):
    model = Variacao
    extra = 1
    fields = ('tamanho', 'cor', 'estoque')


class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'preco', 'disponivel')
    list_filter = ('disponivel',)
    search_fields = ('nome', 'descricao')
    inlines = [VariacaoInline]


admin.site.register(Produto, ProdutoAdmin)
