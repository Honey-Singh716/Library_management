from fastapi import APIRouter,HTTPException,Depends
from sqlalchemy.orm import Session
from typing import Optional

from database import sessionLocal
from models import Book
from schemas import BookCreate,BookResponse,BookUpdate

router = APIRouter()


def get_db():

    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/books",response_model=BookResponse)
def create_book(book:BookCreate,db: Session = Depends(get_db)):
    new_book = Book(
        title = book.title,
        author = book.author,
        pages = book.pages
    )

    db.add(new_book)
    db.commit()

    db.refresh(new_book)

    return new_book


@router.get("/books",response_model=list[BookResponse])
def get_book(
    author: Optional[str] = None,
    db: Session = Depends(get_db)):

    query = db.query(Book)

    if author:
        query = query.filter(Book.author == author)

    books = query.all()

    return books



@router.get("/books/{book_id}",response_model=BookResponse)
def get_book_by_id(
    book_id: int,
    db: Session = Depends(get_db)
):
    
    book = db.query(Book).filter(Book.id == book_id).first()

    if not book:
        raise HTTPException(status_code=404,detail="Book Not Found")
    
    return book


@router.put("/books/{book_id}",response_model=BookResponse)
def update_book(
    book_id: int,
    updated_book: BookUpdate,
    db: Session = Depends(get_db)
):
    book = db.query(Book).filter(Book.id == book_id).first()

    if not book:
        raise HTTPException(status_code=404,detail="Book Not Found")    
    
    if updated_book.title is not None:
        book.title = updated_book.title

    if updated_book.author is not None:
        book.author = updated_book.author
    
    if updated_book.pages is not None:
        book.pages = updated_book.pages
    
    db.commit()

    db.refresh(book)

    return book


@router.delete("/books/{book_id}")
def delete_book(
    book_id: int,
    db: Session = Depends(get_db)
    ):
    book = db.query(Book).filter(Book.id == book_id).first()

    if not book:
        raise HTTPException(status_code = 404,detail = "Book Not Found")
    
    db.delete(book)
    db.commit()

    return {
        "message" : "Book deleted successfully"
    }