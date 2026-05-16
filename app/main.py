from fastapi import FastAPI

from database import engine
from routes.books import router as book_router 
from models import Base


Base.metadata.create_all(bind=engine)
app = FastAPI()
app.include_router(book_router)
