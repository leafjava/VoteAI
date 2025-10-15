from fastapi import APIRouter
from pydantic import BaseModel
from ..utils.parser import parse_deposit_message


router = APIRouter()


class Item(BaseModel):
    name: str
    price: float


# @router.post("/chat")
# async def chat() -> dict:
#     return {"name": item.name, "price": item.price}
#   return {"message": "存入成功"}

# @router.post("/chat")
# async def chat():
#   return {"message": "存入成功"}

# @router.get("/t_pnl")
# async def t_pnl():
#     # return {"name": item.name, "price": item.price}
#   return {"message": "存入成功"}


class ChatRequest(BaseModel):
    message: str


@router.post("/chat")
def chat(payload: ChatRequest):
    message = payload.message
    if "存入" in message:
        amount0 = parse_deposit_message(message)
        return {"存入": str(amount0)}
    elif "收益" in message:
        return {"收益": "3000元"}
    else:
        return {"message": "无法理解您的请求"}
