from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()

book:str = ""

class BookSchema(BaseModel):
    book:str

@app.post("/book")
def create_book(payload:BookSchema)->str:
    global book
    book = payload.book
    return book

@app.get("/book")
def read_book()->str:
    return f"Любимая книга {book}"