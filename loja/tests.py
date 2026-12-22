from django.test import TestCase
from django.urls import reverse

from .models import Produto, Variacao


class VitrineTests(TestCase):
    def test_produto_disponivel_com_estoque_aparece(self):
        produto = Produto.objects.create(nome="Vestido teste", preco="100.00")
        Variacao.objects.create(
            produto=produto, tamanho="M", cor="Azul", estoque=3
        )

        resposta = self.client.get(reverse("vitrine"))

        self.assertContains(resposta, "Vestido teste")


    def test_produto_indisponivel_ou_sem_estoque_nao_aparece(self):
        indisponivel = Produto.objects.create(
            nome="Blusa escondida", preco="50.00", disponivel=False
        )
        Variacao.objects.create(
            produto=indisponivel, tamanho="P", cor="Rosa", estoque=5
        )

        sem_estoque = Produto.objects.create(nome="Saia zerada", preco="70.00")
        Variacao.objects.create(
            produto=sem_estoque, tamanho="M", cor="Preta", estoque=0
        )

        resposta = self.client.get(reverse("vitrine"))

        self.assertNotContains(resposta, "Blusa escondida")
        self.assertNotContains(resposta, "Saia zerada")

    def test_vitrine_vazia_mostra_mensagem(self):
        resposta = self.client.get(reverse("vitrine"))

        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Nenhum produto disponível no momento.")

        
    def test_produto_com_varias_variacoes_aparece_uma_vez(self):
        produto = Produto.objects.create(nome="Conjunto teste", preco="150.00")
        Variacao.objects.create(
            produto=produto, tamanho="P", cor="Verde", estoque=2
        )
        Variacao.objects.create(
            produto=produto, tamanho="M", cor="Verde", estoque=2
        )
        Variacao.objects.create(
            produto=produto, tamanho="G", cor="Preta", estoque=2
        )

        resposta = self.client.get(reverse("vitrine"))

        self.assertContains(resposta, "Conjunto teste", count=1)


class ProdutoTests(TestCase):
    def test_pagina_do_produto_disponivel_abre(self):
        produto = Produto.objects.create(nome="Vestido teste", preco="100.00")

        resposta = self.client.get(reverse("produto", args=[produto.id]))

        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Vestido teste")

    def test_pagina_do_produto_indisponivel_ou_inexistente_da_404(self):
        indisponivel = Produto.objects.create(
            nome="Blusa escondida", preco="50.00", disponivel=False
        )

        resposta_indisponivel = self.client.get(
            reverse("produto", args=[indisponivel.id])
        )
        resposta_inexistente = self.client.get(reverse("produto", args=[9999]))

        self.assertEqual(resposta_indisponivel.status_code, 404)
        self.assertEqual(resposta_inexistente.status_code, 404)

class VariacaoTests(TestCase):
    def test_nao_permite_variacao_duplicada(self):
        from django.db import IntegrityError, transaction

        produto = Produto.objects.create(nome="Vestido teste", preco="100.00")
        Variacao.objects.create(
            produto=produto, tamanho="M", cor="Azul", estoque=3
        )

        with self.assertRaises(IntegrityError), transaction.atomic():
            Variacao.objects.create(
                produto=produto, tamanho="M", cor="Azul", estoque=1
            )

    def test_nome_da_variacao(self):
        produto = Produto.objects.create(nome="Vestido teste", preco="100.00")
        variacao = Variacao.objects.create(
            produto=produto, tamanho="M", cor="Azul", estoque=3
        )

        self.assertEqual(str(variacao), "Vestido teste - M - Azul")