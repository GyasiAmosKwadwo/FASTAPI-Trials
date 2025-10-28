from fastapi import APIRouter


book_router = APIRouter()
pen_router = APIRouter()

@book_router.get("/", status_code=200)
async def get_books(name:str):
    name = name
    books ={
        "book 1": "Book 1",
        "book 2": "Book 2", 
    }
    return {f'hello {name}, you have {books} in your shelves'}

@pen_router.get("/")
async def get_pens():
    pens ={
        "pen 1": "Pen 1",
        "pen 2": "Pen 2", 
    }
    return {"you have these pens": pens}

