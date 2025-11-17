# Sistema de Gerenciamento de Itens (CRUD)

Este é um projeto Full Stack desenvolvido para demonstrar um sistema de autenticação e gerenciamento de itens. O projeto utiliza uma arquitetura modularizada para garantir escalabilidade e boas práticas (Clean Code).

## 🛠 Tecnologias Utilizadas

* **Frontend:** HTML5, CSS3, JavaScript (Vanilla).
* **Backend:** Python (Flask).
* **Banco de Dados:** SQLite.
* **Autenticação:** JWT (JSON Web Token) e Bcrypt (Hash de senhas).

## 📂 Estrutura do Projeto

O projeto foi refatorado para seguir o princípio de Responsabilidade Única:

```text
PROJETO/
│
├── app.py               # Ponto de entrada da aplicação (Start)
├── config.py            # Configurações globais (Chaves, Banco)
├── database.py          # Gerenciamento de conexão com SQLite
├── middleware.py        # Decorator para validação de Tokens JWT
│
├── routes/              # Rotas da API separadas por contexto
│   ├── __init__.py
│   ├── auth_routes.py   # Login e Registro
│   └── item_routes.py   # CRUD de Itens
│
└── frontend/            # Interface do usuário
    ├── index.html
    └── script.js