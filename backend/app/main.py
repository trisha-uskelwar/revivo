from fastapi import FastAPI
from sqlalchemy import text

from .database import engine
from .routes import products, assistant, maintenance, repairs, dashboard, knowledge

app = FastAPI(
    title="Revivo API",
    description="AI-Powered Product Care & Repair Assistant",
    version="1.0.0"
)

app.include_router(products.router)
app.include_router(assistant.router)
app.include_router(maintenance.router)
app.include_router(repairs.router)
app.include_router(dashboard.router)
app.include_router(knowledge.router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Revivo API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return {"status": "healthy", "database": "connected"}
    except Exception as error:
        return {"status": "unhealthy", "error": str(error)}