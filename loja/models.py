from django.db import models


# Create your models here.
class Produto(models.Model):
    CATEGORIA_CHOICES = [
        ('vestidos', 'Vestidos'),
        ('blusas', 'Blusas'),
        ('saias', 'Saias'),
        ('calcas', 'Calças'),
        ('conjuntos', 'Conjuntos'),
        ('outros', 'Outros'),
    ]
    nome = models.CharField(max_length=120)
    descricao = models.TextField(blank=True, null=True)
    preco = models.DecimalField(max_digits=8, decimal_places=2)
    imagem = models.ImageField(upload_to='produtos/', blank=True, null=True)
    disponivel = models.BooleanField(default=True)
    categoria = models.CharField(
        max_length=20,
        choices=CATEGORIA_CHOICES,
        default='outros',
    )
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-criado_em', '-id']

    def __str__(self):
        return self.nome


class Variacao(models.Model):
    TAMANHO_CHOICES = [
        ('P', 'Pequeno'),
        ('M', 'Médio'),
        ('G', 'Grande'),
        ('GG', 'Extra Grande'),
    ]

    produto = models.ForeignKey(
        Produto,
        on_delete=models.CASCADE,
        related_name='variacoes',
    )
    tamanho = models.CharField(max_length=10, choices=TAMANHO_CHOICES, default='M')
    cor = models.CharField(max_length=50)
    estoque = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = 'Variação'
        verbose_name_plural = 'Variações'
        constraints = [
            models.UniqueConstraint(
                fields=['produto', 'tamanho', 'cor'],
                name='unique_variacao_produto_tamanho_cor',
            ),
        ]

    def __str__(self):
        return f'{self.produto.nome} - {self.tamanho} - {self.cor}'
