# Learning Log 📚

[![Python Version](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13%20%7C%203.14-blue.svg)](https://www.python.org/)
[![Django Version](https://img.shields.io/badge/django-6.0%2B-green.svg)](https://www.djangoproject.com/)
[![License](https://img.shields.io/badge/license-MIT-lightgrey.svg)](LICENSE)

O **Learning Log** é um diário de bordo digital completo, projetado para permitir que estudantes e desenvolvedores registrem, categorizem e acompanhem sua jornada de aprendizado contínuo. 

Esta aplicação web permite que cada usuário crie tópicos gerais de estudo (como *"Python"*, *"Django"*, *"Estruturas de Dados"*) e faça anotações detalhadas (entradas) associadas a cada um desses tópicos, ajudando a fixar o conhecimento adquirido no dia a dia.

---

## 🚀 Tecnologias Utilizadas

O projeto foi construído utilizando as melhores práticas do ecossistema Python/Django:
  
*   **[Python](https://www.python.org/)**: Linguagem de programação robusta e versátil que serve como base do sistema.
*   **[Django](https://www.djangoproject.com/) (v6.0+)**: Framework web corporativo baseado no padrão MTV (Model-Template-View) para desenvolvimento ágil e seguro.
*   **[SQLite](https://sqlite.org/)**: Banco de dados relacional leve e embutido usado no ambiente de desenvolvimento local.
*   **[Bootstrap 3](https://getbootstrap.com/docs/3.4/) (via django-bootstrap3)**: Framework CSS moderno utilizado para prover um design totalmente responsivo e agradável a qualquer tela.
*   **[python-dotenv](https://github.com/theofidry/django-dotenv)**: Integração segura para gerenciamento de variáveis de ambiente locais, isolando credenciais críticas de segurança (como a `SECRET_KEY`).

---

## ✨ Principais Funcionalidades

O sistema conta com uma estrutura organizada voltada tanto para usabilidade quanto para segurança de dados:

1.  **Autenticação e Sessão de Usuário:**
    *   Cadastro completo de novos usuários utilizando o `UserCreationForm` seguro do Django.
    *   Fluxos estruturados de login e logout com redirecionamentos inteligentes.
2.  **Isolamento de Dados (Segurança / Multi-tenant):**
    *   Cada usuário possui visão exclusiva e restrita de seus próprios tópicos.
    *   Decoradores `@login_required` para impedir acessos diretos via URL a usuários não autenticados.
    *   Validações explícitas e rigorosas em nível de View para validar se o proprietário do tópico corresponde ao usuário autenticado (`topic.owner == request.user`), gerando erro **HTTP 404** em caso de tentativas de acesso mal-intencionado.
3.  **CRUD Completo de Tópicos e Anotações:**
    *   **Criar (Create):** Formulários dinâmicos integrados ao ORM para adicionar novos tópicos e novas entradas/anotações.
    *   **Visualizar (Read):** Listagem de todos os tópicos cronologicamente e visualização detalhada de um tópico específico contendo todas as anotações organizadas.
    *   **Editar (Update):** Edição rápida de anotações (entradas) existentes mantendo o histórico de data.
4.  **Interface Fluida e Responsiva:**
    *   Estilização baseada em componentes Bootstrap 3 (botões, formulários, alertas, barra de navegação responsiva).

---

## 📸 Demonstração da Interface

### 1. Tela Inicial
![Tela inicial](assets/index.png)

### 2. Tela de Cadastro e Login
![Tela de Cadastro](assets/register.png) ![Tela de Login](assets/login.png)

### 3. Painel de Tópicos do Usuário
![Painel de Topicos](assets/topics.png) ![Adicionar novo tópico](assets/new_topic.png)

### 3. Detalhes do Tópico e Registro de Anotações
![Adicionar novas anotações](assets/new_entry.png) ![Painel de anotações](assets/entrys.png)

---

## 🛠️ Como Executar o Projeto Localmente

Siga o passo a passo a seguir para configurar e rodar o projeto em sua máquina:

### 1. Clonar e Acessar a Pasta do Projeto
Abra o seu terminal e navegue até a pasta do projeto:
```bash
cd learning_log
```

### 2. Configurar o Ambiente Virtual (venv)
Crie um ambiente virtual para isolar as dependências do projeto:
```bash
# Criar o venv
python -m venv ll_env

# Ativar o venv (Windows)
.\ll_env\Scripts\activate

# Ativar o venv (Linux/macOS)
source ll_env/bin/activate
```

### 3. Instalar as Dependências
Instale todos os pacotes necessários especificados no arquivo `requirements.txt`:
```bash
pip install -r requirements.txt
```

### 4. Configurar as Variáveis de Ambiente
Copie o arquivo de exemplo para o seu arquivo `.env` definitivo:
```bash
# Windows (PowerShell)
Copy-Item .env.example .env

# Linux/macOS ou Windows (Git Bash)
cp .env.example .env
```
Abra o arquivo `.env` recém-criado e configure sua chave secreta ou outras variáveis, se desejar.

### 5. Executar as Migrações do Banco de Dados
Gere as tabelas necessárias no banco SQLite local:
```bash
python manage.py migrate
```

### 6. Criar um Superusuário (Acesso ao Painel Admin)
Crie uma conta administrativa para poder acessar a interface interna do Django em `/admin`:
```bash
python manage.py createsuperuser
```
Siga os prompts no terminal para definir nome de usuário, e-mail e senha.

### 7. Iniciar o Servidor de Desenvolvimento
Inicie o servidor local do Django:
```bash
python manage.py runserver
```

Agora, acesse **`http://127.0.0.1:8000/`** no seu navegador para ver o sistema rodando!

---

## 📁 Estrutura do Código e Melhores Práticas

Durante o ciclo de desenvolvimento e refatoração deste projeto, foram implementadas as seguintes boas práticas de qualidade de software:
*   **Docstrings (PEP 257):** Docstrings formais e explicativas em todas as classes de formulários, modelos e funções de views.
*   **Isolamento de Configuração:** Uso do `python-dotenv` para desvincular a chave secreta (`SECRET_KEY`) do código-fonte.
*   **Princípio DRY (Don't Repeat Yourself):** Reuso de formulários e templates para otimizar a estrutura de arquivos.

---

## 🔮 Próximos Passos (Roadmap)

O projeto está em constante evolução. As seguintes funcionalidades e melhorias para as próximas versões:

- [ ] **Gerenciamento Completo de Conteúdo (CRUD):**
  - Implementar a funcionalidade de **exclusão de anotações** (entradas) e **exclusão de tópicos**.
  - Adicionar confirmação modal antes de excluir qualquer registro para evitar perda acidental de dados.
- [ ] **Privacidade e Gestão de Conta:**
  - Implementar a funcionalidade de **exclusão definitiva de conta pelo próprio usuário** (em conformidade com boas práticas de privacidade/LGPD).
  - Opção de alteração de senha.
- [ ] **Redesign e UI/UX:**
  - Migração do Bootstrap 3 para uma versão moderna (Bootstrap 5 ou Tailwind CSS).
  - Implementação de um dashboard visual mais intuitivo e suporte a **Dark Mode** (modo escuro).
- [ ] **Filtros e Busca:**
  - Adicionar barra de pesquisa para localizar anotações específicas por palavras-chave dentro dos tópicos.

---

## 🎓 Créditos e Origem do Projeto

Este projeto foi desenvolvido como parte dos meus estudos no curso de **Análise e Desenvolvimento de Sistemas**, baseado no projeto prático *Learning Log* do livro **"Curso Intensivo de Python"** (Eric Matthes), sob a mentoria e guia do **Prof. Jefferson Lobato** durante o módulo de desenvolvimento web com Django.

As refatorações de código, organização de segurança e implementação de variáveis de ambiente foram executadas por mim como exercício de fixação de boas práticas de mercado.
