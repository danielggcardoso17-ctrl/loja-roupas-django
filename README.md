# Loja de Roupas — Django

E-commerce de roupas femininas feito em Django, para a minha mãe começar a vender roupas. A cliente escolhe a peça no site e fecha o pedido com ela pelo WhatsApp.

> Nome da loja ainda provisório.

## O que já funciona

- Painel no Django Admin para cadastrar produtos
- Cada produto tem nome, descrição, preço, imagem, tamanho (P, M, G, GG), cor, estoque e disponibilidade
- Lista de produtos no painel com colunas de preço, tamanho, cor, estoque e disponibilidade
- Busca por nome e cor, e filtros por tamanho, cor e disponibilidade

## Próximos passos

- Vitrine pública com os produtos disponíveis
- Botão em cada produto para pedir pelo WhatsApp, com a mensagem já pronta
- Deixar a página bonita e funcionando bem no celular

## Como rodar

Crie o ambiente virtual e ative:

```bash
python -m venv venv
source venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Crie as tabelas do banco de dados:

```bash
python manage.py migrate
```

Crie seu usuário administrador:

```bash
python manage.py createsuperuser
```

Suba o servidor:

```bash
python manage.py runserver
```

Depois abra `127.0.0.1:8000/admin` no navegador e entre com seu usuário.

## Verificações

```bash
python manage.py check
python manage.py test
ruff check .
```

## O que eu aprendi

- Como criar um projeto Django e um app
- Como usar ambiente virtual para isolar as dependências do projeto
- Como criar um modelo e transformar ele em tabela com migrations
- Como registrar um modelo no Django Admin e melhorar a lista com colunas, busca e filtros
- Como usar `.gitignore` desde o começo para deixar `venv/`, banco de dados local, fotos enviadas e segredos fora do GitHub
