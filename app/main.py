import logging
import sys

from fastapi import FastAPI

from app.config import settings
from app.database import init_db
from app.routers import addresses

# log to stdout so it shows in terminal
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
)
log = logging.getLogger(__name__)

app = FastAPI(title=settings.app_name, version="1.0.0")
app.include_router(addresses.router)


@app.on_event("startup")
def on_startup():
    init_db()  # create tables if they dont exist
    log.info("Started.")


@app.get("/health")
def health():
    return {"status": "ok"}
