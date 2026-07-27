from fastapi import FastAPI
from app.routes import resume
from app.models.schemas import HealthResponse


def create_application() -> FastAPI:
    application = FastAPI(
        title="Resume Screening AI",
        description="AI-powered resume screening and ATS scoring system",
        version="1.0.0",
        docs_url="/docs",
        redoc_url="/redoc",
    )
    application.include_router(resume.router, prefix="/api/v1", tags=["resume"])
    return application


app = create_application()


@app.get("/", response_model=HealthResponse)
async def root():
    return HealthResponse(status="ok", service="Resume Screening AI", version="1.0.0")
