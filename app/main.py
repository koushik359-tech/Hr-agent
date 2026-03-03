"""FastAPI application entry point."""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.database import engine, Base
from app.api.routes import employees, onboarding, agent, payroll


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()
    logging.basicConfig(level=getattr(logging, settings.log_level))
    logging.getLogger(__name__).info("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="HR Onboarding Agent",
    description="Automated HR onboarding system powered by LangGraph",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(employees.router, prefix="/api/v1")
app.include_router(onboarding.router, prefix="/api/v1")
app.include_router(agent.router, prefix="/api/v1")
app.include_router(payroll.router, prefix="/api/v1")


@app.get("/health")
def health():
    return {"status": "ok", "service": "hr-onboarding-agent"}
