from fastapi import FastAPI, Path, Query, HTTPException
from pydantic import BaseModel, Field
from typing import Optional, List
from starlette import status

app = FastAPI()

# Internal Model
class Book(BaseModel):
    id: int
    title: str
    author: str
    description: str
    rating: int
    published_date: int

# Request Model
class BookRequest(BaseModel):
    title: str = Field(min_length=3)
    author: str = Field(min_length=1)
    description: str = Field(min_length=1, max_length=100)
    rating: int = Field(gt=0, lt=6)
    published_date: int = Field(gt=1999, lt=2031)

    model_config = {
        "json_schema_extra": {
            "example": {
                "title": "A new book",
                "author": "codingwithroby",
                "description": "A new description of a book",
                "rating": 5,
                "published_date": 2029
            }
        }
    }


BOOKS: list[Book] = [
    Book(id=1, title="The Quantum Mind", author="Dr. Elena Weiss", description="An exploration of how quantum physics connects with human consciousness.", rating=5, published_date=2025),
    Book(id=2, title="Zero to Backend", author="Marcus Lin", description="A practical guide to building scalable backend systems from scratch.", rating=4, published_date=2024),
    Book(id=3, title="Digital Nomad Life", author="Sofia Alvarez", description="Stories and strategies from a life of working remotely around the world.", rating=3, published_date=2023),
    Book(id=4, title="AI Tomorrow", author="Nathan Cole", description="A deep dive into the future of artificial intelligence and its impact on society.", rating=5, published_date=2029),
    Book(id=5, title="Clean Code Habits", author="Priya Sharma", description="Lessons and practices for writing maintainable and readable code.", rating=5, published_date=2026),
    Book(id=6, title="Startup Breakdown", author="Leo Fischer", description="Analyzing why startups fail and how to avoid common mistakes.", rating=4, published_date=2022),
    Book(id=7, title="Cybersecurity Basics", author="Anna Müller", description="An introduction to protecting systems and data in the digital age.", rating=3, published_date=2025),
    Book(id=8, title="The Art of Focus", author="Daniel Carter", description="Techniques to improve concentration and productivity in a distracted world.", rating=4, published_date=2021),
    Book(id=9, title="Cloud Architecture 101", author="Raj Patel", description="Understanding cloud systems and designing resilient architectures.", rating=5, published_date=2028),
    Book(id=10, title="Data Science Essentials", author="Emily Zhang", description="Core concepts and tools for analyzing and interpreting complex data.", rating=4, published_date=2027),
]


# GET all books (with optional filters)
@app.get("/books", response_model=List[Book], status_code=status.HTTP_200_OK)
async def read_books(
    rating: Optional[int] = Query(default=None, gt=0, lt=6),
    published_date: Optional[int] = Query(default=None, gt=1999, lt=2031)
):
    results = BOOKS

    if rating is not None:
        results = [b for b in results if b.rating == rating]

    if published_date is not None:
        results = [b for b in results if b.published_date == published_date]

    return results


# GET single book
@app.get("/books/{book_id}", response_model=Book, status_code=status.HTTP_200_OK)
async def read_book(book_id: int = Path(gt=0)):
    for book in BOOKS:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404, detail="Item not found")


# CREATE book
@app.post("/books", response_model=Book, status_code=status.HTTP_201_CREATED)
async def create_book(book_request: BookRequest):
    new_id = BOOKS[-1].id + 1 if BOOKS else 1
    new_book = Book(id=new_id, **book_request.model_dump())
    BOOKS.append(new_book)
    return new_book


# UPDATE book
@app.put("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def update_book(book_id: int, book_request: BookRequest):
    for i, book in enumerate(BOOKS):
        if book.id == book_id:
            updated_book = Book(id=book_id, **book_request.model_dump())
            BOOKS[i] = updated_book
            return

    raise HTTPException(status_code=404, detail="Item not found")


# DELETE book
@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int = Path(gt=0)):
    for i, book in enumerate(BOOKS):
        if book.id == book_id:
            BOOKS.pop(i)
            return

    raise HTTPException(status_code=404, detail="Item not found")