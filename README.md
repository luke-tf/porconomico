# 🐷 Porconomico

Um aplicativo elegante e intuitivo para gerenciamento de finanças pessoais, desenvolvido com Django REST Framework e React.

![Porconomico](https://img.shields.io/badge/Status-Em%20Desenvolvimento-yellow)
![Python](https://img.shields.io/badge/Python-3.11-blue)
![React](https://img.shields.io/badge/React-18.2-blue)
![Django](https://img.shields.io/badge/Django-5.0-green)

## ✨ Funcionalidades

- ✅ **Gestão de Transações** - Adicione, edite e exclua receitas e despesas
- ✅ **Saldo em Tempo Real** - Acompanhe seu saldo atualizado automaticamente
- ✅ **Parcelamento** - Transações parceladas com cálculo automático
- ✅ **Interface Responsiva** - Design adaptável para desktop e mobile
- ✅ **Porquinho Animado** - Visualização divertida do seu estado financeiro

## 🛠️ Tecnologias

**Backend:**
- Python 3.11
- Django 5.0
- Django REST Framework
- SQLite

**Frontend:**
- React 18.2
- Context API
- Axios
- CSS Modules

## 🚀 Como Executar

### Pré-requisitos
- Python 3.11+
- Node.js 18+
- npm ou yarn

### Backend (Django)
```bash
cd backend

# Criar ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate  # Windows

# Instalar dependências
pip install -r requirements.txt

# Executar migrações
python manage.py migrate

# Criar superusuário (opcional)
python manage.py createsuperuser

# Executar servidor
python manage.py runserver