# Concessionária de Veículos

Este projeto é uma aplicação web para gerenciar a venda de carros e motos, permitindo a adição, edição, exclusão e visualização de veículos. A aplicação foi desenvolvida utilizando Flask e SQLAlchemy.

## Estrutura do Projeto

- **app.py**: Ponto de entrada da aplicação. Configura o aplicativo Flask, define as rotas e gerencia as operações de CRUD (criação, leitura, atualização e exclusão) para os veículos.
  
- **models.py**: Define o modelo de dados para os veículos, utilizando SQLAlchemy para estruturar o banco de dados com campos como tipo, cor, modelo, ano de fabricação, ano de emplacamento, marca e quilometragem.
  
- **requirements.txt**: Lista as dependências do projeto, incluindo Flask e Flask-SQLAlchemy, necessárias para o funcionamento da aplicação.
  
- **README.md**: Documentação do projeto, contendo instruções sobre como configurar e executar a aplicação.
  
- **templates/index.html**: Template HTML que exibe a lista de veículos e um formulário para adicionar novos veículos, utilizando a sintaxe do Jinja2 para renderizar dados dinâmicos.
  
- **templates/edit.html**: Template HTML que exibe um formulário para editar as informações de um veículo existente, preenchendo os campos com os dados do veículo selecionado.
  
- **static/style.css**: Contém estilos CSS para a aplicação, permitindo a personalização da aparência dos templates HTML.

## Como Executar a Aplicação

1. Clone o repositório:
   ```
   git clone <URL do repositório>
   cd concessionaria
   ```

2. Instale as dependências:
   ```
   pip install -r requirements.txt
   ```

3. Execute a aplicação:
   ```
   python app.py
   ```

4. Acesse a aplicação no navegador em `http://127.0.0.1:5000/`.

## Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou pull requests.