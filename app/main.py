from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import router as api_router
from app.routes import router as routes_router
from app.config import get_settings

settings = get_settings()


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.APP_NAME,
        version="0.1.0",
    )

    # Разрешаем фронтенду (Next.js) обращаться к API
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # для MVP — ок
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Подключаем роуты
    app.include_router(api_router, prefix="/api")
    app.include_router(routes_router, prefix="/api")

    return app


app = create_app()