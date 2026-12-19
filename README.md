# API de Gerenciamento de Consultas Médicas — Lacrei Saúde

API RESTful desenvolvida em **Python**, **Django 5** e **Django REST Framework** para gerenciamento de pessoas profissionais da saúde e agendamento de consultas médicas, com foco em segurança, qualidade de código, testes automatizados e preparação para ambiente de produção.

---

## 🛠️ Tecnologias Utilizadas

* **Linguagem & Framework:** Python 3.13 / 3.12, Django 5, Django REST Framework
* **Gerenciador de Dependências:** Poetry
* **Banco de Dados:** PostgreSQL 16
* **Autenticação:** JWT (`djangorestframework-simplejwt`)
* **Containerização:** Docker & Docker Compose
* **Qualidade & Testes:** `APITestCase`, `coverage` (mínimo 70%), Ruff (lint/format)
* **CI/CD:** GitHub Actions

---

## 📋 Funcionalidades e Endpoints

Todos os retornos da API estão em **JSON** e protegidos por autenticação **Bearer JWT** (exceto a geração/renovação de token).

| Método | Endpoint | Descrição |
| :--- | :--- | :--- |
| `POST` | `/api/token/` | Obtém o par de tokens JWT (`access` e `refresh`) |
| `POST` | `/api/token/refresh/` | Renova o token `access` |
| `GET` | `/api/profissionais/` | Lista pessoas profissionais cadastradas |
| `POST` | `/api/profissionais/` | Cadastra uma nova pessoa profissional |
| `GET / PUT / PATCH / DELETE` | `/api/profissionais/<id>/` | Detalha, atualiza ou remove uma pessoa profissional |
| `GET` | `/api/consultas/` | Lista todas as consultas |
| `GET` | `/api/consultas/?profissional_id=<id>` | Busca consultas filtrando pelo ID da pessoa profissional |
| `POST` | `/api/consultas/` | Agenda uma nova consulta vinculada a uma pessoa profissional |
| `GET / PUT / PATCH / DELETE` | `/api/consultas/<id>/` | Detalha, atualiza ou cancela uma consulta |

---

## 🔐 Segurança Implementada

* **Sanitização e Validação:** Limpeza de strings (`strip()`) e validações de negócio nos *serializers* (nome social mínimo, contato válido e bloqueio de agendamento em datas passadas).
* **Proteção contra SQL Injection:** Uso exclusivo do ORM do Django nas consultas ao banco de dados.
* **CORS:** Configurado via `django-cors-headers` lendo origens permitidas a partir da variável `CORS_ALLOWED_ORIGINS`.
* **Autenticação JWT:** Exigência de token Bearer válido nos endpoints de recursos (`IsAuthenticated`).
* **Proteção de Credenciais:** Arquivo `.env` ignorado no `.gitignore`; apenas `.env.example` com *placeholders* é versionado.

---

## 🚀 Setup do Ambiente

### 1. Variáveis de Ambiente
Clone o repositório e crie o arquivo `.env` a partir do exemplo:

```bash
cp .env.example .env
```
---

## 🤖 Uso de IA e Refatoração

**Durante o desenvolvimento deste projeto, utilizei o Gemini como ferramenta de apoio para:**

### 1.  Estruturação do roadmap de tarefas e revisão da ordem de execução.

### 2. Apoio na configuração inicial do Dockerfile, docker-compose.yml e pipeline .github/workflows/ci.yml.

### 3. Esclarecimento de erros de ambiente no Windows (PATH do Poetry, sincronização do poetry.lock no Docker e conexão do Django com PostgreSQL via .env).

### 4. Revisão de boas práticas nos Serializers, ViewSets e cobertura de testes com APITestCase.

### 5. Refatorações e cuidados aplicados: Todo código sugerido foi revisado, adaptado para a estrutura real do projeto (API_CONSULTAS / web_project) e testado localmente/via Docker. Nenhuma credencial real, token ou dado pessoal sensível foi enviado nos prompts (em conformidade com a LGPD).
