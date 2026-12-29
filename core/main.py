import logging

from fastapi import Depends, FastAPI, HTTPException, Request

from .frameworks import seed_all_frameworks, FRAMEWORK_NAMES
from engine import check_model_available
from .store import init_db
from .routers import upload, chat, report, engagements

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# The names of this computer ("testserver" is the pretend name the tests use)
OWN_NAMES = ("127.0.0.1", "localhost", "testserver")

def only_fortis_page(request: Request) -> None:
    """Refuse requests from other websites, so they can't use Fortis in secret."""
    own_address = str(request.base_url).rstrip("/")
    sender = request.headers.get("origin")  # the page that sent it, if the browser says
    if request.url.hostname not in OWN_NAMES or sender not in (None, own_address):
        raise HTTPException(403, "Fortis only accepts requests from its own page.")


app = FastAPI(
    title="Fortis — AI Cybersecurity Advisor",
    version="1.0.0",
    dependencies=[Depends(only_fortis_page)],
)

app.include_router(engagements.router)
app.include_router(upload.router)
app.include_router(chat.router)
app.include_router(report.router)


@app.on_event("startup")
async def startup():
    logger.info("Initializing client/engagement database")
    init_db()
    logger.info("Seeding framework reference corpus: %s", FRAMEWORK_NAMES)
    seed_all_frameworks()
    warning = await check_model_available()
    if warning:
        logger.warning(warning)


@app.get("/health")
async def health():
    model_warning = await check_model_available()
    return {
        "status": "ok" if not model_warning else "degraded",
        "detail": model_warning,
        "frameworks_loaded": FRAMEWORK_NAMES,
    }
