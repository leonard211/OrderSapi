from fastapi import APIRouter

orders_router = APIRouter(prefix="/orders", tags=["orders"])

@orders_router.get("/")
async def index():
    return { "message": "Auth router begins here"}