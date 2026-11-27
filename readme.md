# Bibliotecas da aplicação
pip install fastapi uvicorn sqlalchemy passlib[crypt] python-jose[cryptography] python-dotenv python-multipart

# Executar a aplicação
uvicorn main:app --reload


# Modulo para migrar classes para a base de dados
pip install alembic
alembic init alembic


# Configuracoes alembic

No ficheiro alembic.int, alterar o caminho da base de dados (sqlaclchemy.url)
No ficheiro env.py, importar a variavel a base
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

Ainda no ficheiro env.py, antes da linha targeyt_metadata
from models import Base
target_metadata = Base.metadata


# Criar o ficheiro de migração
alembic revision --autogenerate -m "nome_migracao"

# Executar a migração

alembic upgrade head