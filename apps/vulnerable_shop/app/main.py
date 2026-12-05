from fastapi import FastAPI
from app.api.routes import health, request_lab

def create_app() -> FastAPI:
    app = FastAPI(title="Vulnerable Shopping Application")
    app.include_router(health.router)
    app.include_router(request_lab.router)
    return app

app = create_app()

