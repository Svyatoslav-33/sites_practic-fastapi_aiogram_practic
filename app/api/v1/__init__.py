from fastapi import APIRouter 

from app.api.v1.shop import router as shop_router

api_router = APIRouter()

@api_router.get("/")
async def api_root():
  return {"message": "API v1 работает!"}

api_router.include_router(shop_router)