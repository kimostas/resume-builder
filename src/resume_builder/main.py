from fastapi import FastAPI
from .database import Base, engine
from .routers import auth, experience

# Создаём таблицы при старте (для учебного проекта; позже — Alembic)
Base.metadata.create_all(bind=engine)

from fastapi import FastAPI

app = FastAPI(
    title="Resume Builder API",
    version="0.1.0",
    telemetry={
        "tracing": False,
        "metrics": False,
        "logs": False,
        "operation_spans": False,
        "auto_configure": False,
    },
)

app.include_router(auth.router)
app.include_router(experience.router)


@app.get("/health")
def health():
    return {"status": "ok"}