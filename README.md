# Loja de Roupas — Django

E-commerce de roupas femininas feito em Django, para a minha mãe começar a vender roupas. A cliente escolhe a peça no site, escolhe tamanho e cor, e fecha o pedido com ela pelo WhatsApp.

> Nome da loja ainda provisório.

## O que já funciona

- Painel no Django Admin, em português, para cadastrar produtos
- Cada produto tem nome, descrição, preço, imagem, categoria, data de cadastro e disponibilidade
- Categorias fixas: Vestidos, Blusas, Saias, Calças, Conjuntos e Outros
- Variações por produto: tamanho (P, M, G, GG), cor e estoque de cada combinação, cadastradas dentro da tela do produto no Admin
- Vitrine pública com header, menu, barra de pesquisa, botões de categoria, grade de produtos e rodapé, feita com template Django e Tailwind
- Fontes Montserrat nos títulos e Inter nos textos
- Busca de verdade por nome, descrição, categoria e cor da variação
- Filtro por categoria funcionando junto com a busca
- Troca de categoria e pesquisa sem recarregar a página nem mover o scroll, e limpeza automática ao apagar a pesquisa
- Mensagem própria quando a busca ou o filtro não encontra nenhuma peça, com botão para limpar busca e filtros
- Produtos cadastrados mais recentemente aparecem primeiro na vitrine
- A vitrine mostra só produtos disponíveis e com pelo menos uma variação em estoque
- Página do produto ao clicar no cartão, com foto maior, descrição, preço e escolha de tamanho e cor
- Variação sem estoque não pode ser escolhida, e combinação que não existe não pode ser pedida
- Botão "Pedir pelo WhatsApp" dentro da página do produto, com a mensagem já pronta com nome da peça, tamanho, cor e preço com vírgula
- Botão flutuante de WhatsApp sempre visível na vitrine e na página do produto
- O número de WhatsApp e a chave secreta do Django ficam fora do código, em arquivo `.env`, que não vai para o GitHub
- 13 testes automáticos cobrindo vitrine, busca, categorias, ordenação, página do produto e variações

## Próximos passos

- Preço com vírgula também na vitrine e na página do produto
- Selos de peça nova e estoque baixo
- Informações para compartilhamento do link da loja
- Publicar a loja na internet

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

Crie um arquivo `.env` na pasta do projeto com uma chave secreta sua e o número de WhatsApp da loja, só dígitos, com código do país e DDD:

```bash
SECRET_KEY=coloque-uma-chave-secreta-sua-aqui
WHATSAPP_NUMERO=5591999999999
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

Depois abra `127.0.0.1:8000` no navegador para ver a vitrine, e `127.0.0.1:8000/admin` para o painel.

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
- Como criar views, URLs e templates para a vitrine pública
- Como reaproveitar header e rodapé com um template base
- Como servir as fotos dos produtos em desenvolvimento
- Como guardar segredos fora do código com arquivo `.env`
- Como modelar variações de produto com tamanho, cor e estoque por combinação, usando ForeignKey
- Como mostrar as variações dentro da tela do produto no Admin, com inline
- Como montar link de pedido no WhatsApp com a mensagem pronta conforme as escolhas da cliente
- Como filtrar produtos combinando busca por texto e categoria
- Como ordenar produtos pela data de cadastro, do mais novo para o mais antigo
- Como escrever testes automáticos para proteger a vitrine, a busca e as categorias