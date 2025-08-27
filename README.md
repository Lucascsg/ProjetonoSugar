noSugar - Planejador de Dietas 🥗
Um aplicativo web completo para planejamento de dietas Low Carb, desenvolvido como projeto de semestre. O sistema permite que usuários se cadastrem, façam login, escolham um plano de refeições semanal, visualizem em um calendário e salvem anotações diárias.

🎥 Demonstração Rápida
(Dica: Grave um pequeno vídeo ou GIF do seu projeto funcionando e coloque aqui para uma visualização imediata!)

✨ Funcionalidades Principais
✅ Autenticação de Usuários: Sistema completo de Cadastro e Login.

🔐 Segurança: Senhas de usuários são criptografadas (hashing) antes de serem salvas.

🛡️ Páginas Protegidas: Acesso ao painel principal (Calendário e Dietas) somente para usuários logados.

📅 Planejamento de Dietas: O usuário pode escolher entre 3 planos de dieta Low Carb para cada dia da semana.

🗓️ Visualização em Calendário: O plano salvo é exibido de forma clara em um calendário semanal.

📝 Anotações Diárias: Funcionalidade para salvar e carregar anotações de texto para o usuário.

📤 Logout Seguro: Encerramento da sessão do usuário.

🛠️ Tecnologias Utilizadas
O projeto foi construído utilizando tecnologias modernas para o front-end, back-end e banco de dados.

Categoria

Ferramenta

Front-End

HTML5 CSS3

Back-End

Python Flask Flask-SQLAlchemy Flask-Login

Banco de Dados

SQLite

Design

Figma

Ambiente

Visual Studio Code

🚀 Como Executar o Projeto
Para rodar este projeto localmente, siga os passos abaixo:

1. Pré-requisitos:

Ter o Python instalado.

Ter o Git instalado (opcional, para clonar).

2. Clone o Repositório:

git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio

3. Crie e Ative o Ambiente Virtual:

# Criar o ambiente
python -m venv venv

# Ativar no Windows
.\venv\Scripts\activate

4. Instale as Dependências:
O arquivo requirements.txt contém todas as bibliotecas Python necessárias.

pip install -r requirements.txt

5. Crie o Banco de Dados:
Este comando irá criar o arquivo database.db com as tabelas necessárias.

flask shell
>>> from app import db
>>> db.create_all()
>>> exit()

6. Rode o Servidor:
Use o comando abaixo para iniciar a aplicação em modo de depuração.

flask --app app --debug run

O site estará disponível no seu navegador no endereço: http://127.0.0.1:5000

📂 Estrutura do Projeto
├── static/             # Contém todos os arquivos estáticos (CSS, imagens)
├── templates/          # Contém todos os arquivos HTML
├── venv/               # Pasta do ambiente virtual (ignorada pelo .gitignore)
├── app.py              # Arquivo principal da aplicação Flask (back-end)
├── database.db         # Arquivo do banco de dados SQLite
├── requirements.txt    # Lista de dependências Python
└── README.md           # Este arquivo

👨‍💻 Autor
Desenvolvido por Lucas Casagrande Silva.
