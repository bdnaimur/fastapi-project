
from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.database.connection import connect_db, close_db
from app.routes.auth import router as auth_router

@asynccontextmanager
async def lifespan(app: FastAPI):

    # Application startup
    await connect_db()

    yield

    # Application shutdown
    await close_db()


app = FastAPI(lifespan=lifespan)

# Register authentication router
app.include_router(auth_router)


@app.get("/")
async def home():
    return {
        "message": "Welcome to FastAPI, Naimur",
        "status": "success"
    }
