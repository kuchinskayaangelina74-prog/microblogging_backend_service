from fastapi import FastAPI
from fastapi.exceptions import HTTPException
from fastapi.staticfiles import StaticFiles

from app.core.config import settings
from app.core.exceptions import http_exception_handler
from app.api.router import api_router

from app.db.session import SessionLocal
from app.models.user import User


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.app_name,
        docs_url="/docs",
        redoc_url="/redoc",
    )

    @app.on_event("startup")
    async def startup():
        db = SessionLocal()

        user = db.query(User).filter(User.api_key == "test").first()
        if not user:
            user = User(
                name="Angelina",
                api_key="test"
            )
            db.add(user)
            db.commit()

        db.close()

    app.add_exception_handler(HTTPException, http_exception_handler)
    app.include_router(api_router)

    app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")
    app.mount("/media", StaticFiles(directory="media"), name="media")

    app.mount(
        "/",
        StaticFiles(directory="dist", html=True),
        name="frontend",
    )

    return app


app = create_app()
