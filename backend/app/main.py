
from fastapi import FastAPI

from app.core.database import engine, Base
from app.models.lead import Lead
from app.api.routes.leads import router as lead_router
from app.api.routes.ai import router as ai_router
from app.api.routes.agent import router as agent_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FlowPilot API",
    description="AI-powered Business Operations Agent",
    version="1.0.0"
)

app.include_router(lead_router)
app.include_router(ai_router)
app.include_router(agent_router)


@app.get("/")
def root():
    return {"message": "Welcome to FlowPilot API", "status": "running"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
