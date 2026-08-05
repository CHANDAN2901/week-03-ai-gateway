from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.api.routes import router
from app.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0",
)

app.include_router(router)

# Serves every file in app/static as-is at /static/<filename> — e.g.
# app/static/dashboard.html becomes reachable at /static/dashboard.html.
app.mount("/static", StaticFiles(directory="app/static"), name="static")