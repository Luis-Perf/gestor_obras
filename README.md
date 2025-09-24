# Objetivo

Criação de um backend simples, bem estruturado e organizado para gestão de obras. Feito em FastAPI, com SQLAlchemy (ORM), PostgreSQL e migrações via Alembic. Autenticação via JWT e senhas com bcrypt.

---

## 🔧 Arquitetura

Arquitetura

- **FastAPI** para a camada HTTP (rotas, validação com Pydantic, docs automáticas).
- **SQLAlchemy 2.x** para ORM/conexão com Postgres (parametrização segura contra SQL injection).
- **Alembic** para versionar o schema (upgrade/downgrade controlado).
- **JWT (python-jose)** para autenticação stateless.
- **Passlib[bcrypt]** para hash de senha.
- **pydantic-settings** para configurações via .env.

Fluxo: API (FastAPI) → Schemas (Pydantic) → DB Session (get_db) → Models (SQLAlchemy) → resposta tipada (response_model).

---

## 📁 Estrutura de Pastas até o momento

```
gestor_obras/
├── .env
├── .gitignore
├── alembic.ini            # (ou use .example)
├── alembic/
│   ├── env.py
│   └── versions/
├── app/
│   ├── main.py
│   ├── core/
│   │   ├── config.py
│   │   └── security.py
│   ├── db/
│   │   ├── base.py
│   │   └── models/
│   │       ├── users.py
│   │       ├── obras.py
│   │       └── pendencias.py
│   ├── api/
│   │   └── v1/
│   │       ├── auth.py
│   │       ├── users.py
│   │       └── obras.py
│   └── domain/
│       └── schemas/
│           ├── users.py
│           ├── auth.py
│           ├── obras.py
│           └── pendencias.py
├── README.md

```

---

## 🚀 Como Rodar Localmente

## Pré-requisitos

- Python 3.11+
- PostgreSQL (testado em 15/17)

### Passos:

```bash
# 1. Entre na pasta do projeto
cd gestor_obras (ou como optou por salvar)

# 2. Crie a venv e ative
python -m venv .venv
. .\.venv\Scripts\Activate.ps1

# 3. Instale as dependências
pip install fastapi uvicorn pydantic-settings SQLAlchemy psycopg[binary] alembic passlib[bcrypt] "bcrypt<4" python-jose[cryptography]

# 4. Crie o .env na raiz da pasta, exemplo:
APP_NAME=Gestor de Obras
VERSION=0.1.0
DATABASE_URL=postgresql+psycopg://gestor_user:SUA_SENHA@localhost:5432/gestor_obras 
JWT_SECRET=troque-isto
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
# Se a senha tiver @:/?#%+ etc., use percent-encode

# 5. Crie o usuário e banco no PostgreeSQL
CREATE ROLE gestor_user WITH LOGIN PASSWORD 'SUA_SENHA';
CREATE DATABASE gestor_obras OWNER gestor_user ENCODING 'UTF8';

# 6. Inicie o alembic
alembic init alembic

# 7. Configurar alembic.ini com a mesma URL do .env ou exportar DATABASE_URL no terminal:
[alembic]
script_location = alembic
sqlalchemy.url = postgresql+psycopg://gestor_user:SUA_SENHA@localhost:5432/gestor_obras

# 8. Gerar a migração e aplicar
alembic revision --autogenerate -m "mensagem"
alembic upgrade head

# 9. Rodar o servidor 
uvicorn app.main:app --reload
# ou
python -m uvicorn app.main:app --reload

# Para ver as rotas e documentações acesse com o servidor ligado: http://127.0.0.1:8000/docs

```

## 📌 Notas

Este projeto é fictício, com dados criados apenas para fins demonstrativos e educacionais.  


