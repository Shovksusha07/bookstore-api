from fastapi import FastAPI, HTTPException

app = FastAPI(title="Bookstore API")

# Тимчасове сховище даних (в памʼяті)
books = []
authors = ["Robert Martin", "Martin Fowler"]


@app.get("/")
def root():
    return {"message": "Bookstore API is running"}


@app.get("/books")
def get_books():
    return books


@app.post("/books", status_code=201)
def create_book(book: dict):
    if "title" not in book:
        raise HTTPException(status_code=400, detail="Title is required")

    book["id"] = len(books) + 1
    books.append(book)
    return book


@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")


@app.put("/books/{book_id}")
def update_book(book_id: int, updated_book: dict):
    for book in books:
        if book["id"] == book_id:
            book.update(updated_book)
            return book
    raise HTTPException(status_code=404, detail="Book not found")


@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            return {"message": "Book deleted"}
    raise HTTPException(status_code=404, detail="Book not found")


@app.get("/authors")
def get_authors():
    return authors