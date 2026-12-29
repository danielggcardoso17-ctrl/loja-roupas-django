from django.db import IntegrityError, transaction
from django.test import TestCase
from django.urls import reverse

from .models import Produto, Variacao


class VitrineTests(TestCase):
    def criar_produto(self, nome, categoria="outros", cor="Azul"):
        produto = Produto.objects.create(
            nome=nome,
            preco="100.00",
            categoria=categoria,
        )
        Variacao.objects.create(
            produto=produto,
            tamanho="M",
            cor=cor,
            estoque=3,
        )
        return produto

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

    def test_busca_encontra_pela_cor(self):
        self.criar_produto("Vestido Floral", categoria="vestidos", cor="Azul")
        self.criar_produto("Blusa Lisa", categoria="blusas", cor="Rosa")

        resposta = self.client.get(reverse("vitrine"), {"q": "azul"})

        self.assertContains(resposta, "Vestido Floral")
        self.assertNotContains(resposta, "Blusa Lisa")

    def test_filtro_por_categoria(self):
        self.criar_produto("Vestido Floral", categoria="vestidos", cor="Azul")
        self.criar_produto("Blusa Lisa", categoria="blusas", cor="Rosa")

        resposta = self.client.get(
            reverse("vitrine"),
            {"categoria": "blusas"},
        )

        self.assertContains(resposta, "Blusa Lisa")
        self.assertNotContains(resposta, "Vestido Floral")

    def test_busca_e_categoria_juntas(self):
        self.criar_produto("Vestido Azul", categoria="vestidos", cor="Azul")
        self.criar_produto("Vestido Rosa", categoria="vestidos", cor="Rosa")
        self.criar_produto("Blusa Azul", categoria="blusas", cor="Azul")

        resposta = self.client.get(
            reverse("vitrine"),
            {"categoria": "vestidos", "q": "azul"},
        )

        self.assertContains(resposta, "Vestido Azul")
        self.assertNotContains(resposta, "Vestido Rosa")
        self.assertNotContains(resposta, "Blusa Azul")

    def test_categoria_invalida_e_ignorada(self):
        self.criar_produto("Vestido Floral", categoria="vestidos", cor="Azul")

        resposta = self.client.get(
            reverse("vitrine"),
            {"categoria": "banana"},
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Vestido Floral")

    def test_produto_mais_novo_aparece_primeiro(self):
        self.criar_produto("Produto Antigo", categoria="vestidos", cor="Azul")
        self.criar_produto("Produto Novo", categoria="vestidos", cor="Rosa")

        resposta = self.client.get(reverse("vitrine"))
        nomes = [produto.nome for produto in resposta.context["produtos"]]

        self.assertEqual(nomes, ["Produto Novo", "Produto Antigo"])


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