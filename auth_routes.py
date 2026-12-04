from fastapi import APIRouter, Depends
from models import User, db
from sqlalchemy.orm import sessionmaker
from dependencies import get_session
from main import CRYPT_CONTEXT

auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.get("/")
async def index():
    return { "message": "Auth router begins here"}

@auth_router.post("/register")
async def register(name: str, email: str, password: str, session = Depends(get_session)):
    #Abrir uma sessao
    Session = sessionmaker(bind=db)
    session = Session()

    # Saber se ja tenho na tabela de utilizadores um utilizador com este email

    user = session.query(User).filter(User.email==email).first()

    if user: # Se ja existe o utilizador
        return {"message": "An user with this email address already exists"}
    else:
        password_crypt = CRYPT_CONTEXT.hash(password)
        new_user = User(name,email,password_crypt)
        session.add(new_user)
        session.commit()
        return {"message": "User registered with sucess"}