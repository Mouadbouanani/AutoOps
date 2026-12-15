from fastapi import FastAPI
from backend.app.api.routes.deployments import router as deployments_router
from backend.app.db.database import Base, engine
from backend.app.models.server import Server
from backend.app.api.routes.servers import router as servers_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AutoOps API",
    description="IT Infrastructure Automation Platform",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to AutoOps",
        "status": "running"
    }


@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "application": "AutoOps",
        "version": "1.0.0"
    }

app.include_router(deployments_router)
app.include_router(servers_router)
