from fastapi import FastAPI
from .routers import chat
from .routers import trade

def create_app() -> FastAPI:
    app = FastAPI(title="Backend2 FastAPI Demo")

    # Routers
    app.include_router(chat.router, prefix="/api", tags=["chat"])
    app.include_router(trade.router, prefix="/api", tags=["trade"])

    @app.get("/health")
    async def health() -> dict:
        return {"status": "ok"}

    @app.get("/")
    async def root() -> dict:
        return {"message": "FastAPI demo is running"}

    return app


app = create_app()


