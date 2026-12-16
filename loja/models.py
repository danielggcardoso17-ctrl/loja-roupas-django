from django.db import models


# Create your models here.
class Produto(models.Model):
    nome = models.CharField(max_length=120)
    descricao = models.TextField(blank=True, null=True)
    preco = models.DecimalField(max_digits=8, decimal_places=2)
    imagem = models.ImageField(upload_to='produtos/', blank=True, null=True)
    tamanho = models.CharField(max_length=10, choices=[('P', 'Pequeno'), ('M', 'Médio'), ('G', 'Grande'), ('GG', 'Extra Grande')], default='M')
    cor = models.CharField(max_length=20)
    estoque = models.PositiveIntegerField(default=0)
    disponivel = models.BooleanField(default=True)

    def __str__(self):
        return self.nome