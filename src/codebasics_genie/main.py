from fastapi import FastAPI

from codebasics_genie.api.v1.routes import health
from codebasics_genie.core.config import get_settings

app = FastAPI(title=get_settings().app_name, version="0.1.0")
app.include_router(health.router, prefix="/api/v1")
