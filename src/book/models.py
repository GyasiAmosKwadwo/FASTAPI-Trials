from sqlmodel import SQLModel, Field
from uuid import uuid4, UUID as uuid


class Book(SQLModel, table=True):
    __table_name__ = "books"
    id:UUID = Field(default_factory=uuid4, primary_key=True)
    title: str
    author: str
    description: str 
    rating: float 
    publisher: str 
