from django.contrib import admin

# Register your models here.
from .models import Produto


class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'preco', 'tamanho', 'cor', 'estoque', 'disponivel')
    list_filter = ('disponivel', 'tamanho', 'cor')
    search_fields = ('nome', 'cor')

admin.site.register(Produto, ProdutoAdmin)
