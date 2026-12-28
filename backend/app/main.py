from contextlib import asynccontextmanager

from fastapi import FastAPI

from .config import settings
from . import migrate
from .routers import (announcements, auth, bills, dashboard, devices, leases, me, notifications, overview,
                      readings, requests, tenants, legal)


@asynccontextmanager
async def lifespan(_: FastAPI):
    migrate.upgrade()
    yield


app = FastAPI(title="Haven Heights API", version="0.1.0", lifespan=lifespan)
for module in (auth, me, tenants, leases, readings, bills, requests, announcements, notifications, dashboard,
               overview, devices, legal):
    app.include_router(module.router)


@app.get("/health", tags=["meta"])
def health():
    return {"status": "ok"}
