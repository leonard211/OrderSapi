from fastapi import FastAPI

app = FastAPI()

from auth_routes import auth_router
from orders_routes import orders_router

# rotas
app.include_router(auth_router) #127.0.0.1:8000/auth
app.include_router(orders_router) #127.0.0.1:8000/orders