from fastapi import FastAPI
from src.book.routes import book_router, pen_router
from contextlib import asynccontextmanager
from db.main import get_session



@asynccontextmanager
async def life_span(app: FastAPI):
    print("Starting up...")
    await get_session()
    yield
    print("Shutting down...")


app = FastAPI(
    title="My Book Test API",
      version="1.0.0",
      lifespan=life_span
      )

app.include_router(book_router, prefix="/api/v1/books", tags=["books"])
app.include_router(pen_router, prefix="/api/v1/pens", tags=["pens"])


