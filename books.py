from fastapi import Body,FastAPI
 
app = FastAPI()
 
BOOKS=[
    {'title': 'Title One','author':'Author 1','category':'history' },
    {'title': 'Title Two','author':'Author 2','category':'None' },
    {'title': 'Title Three','author':'Author 3','category':'science' },
    {'title': 'Title Four','author':'Author 4','category':'None' },
    {'title': 'Title Five','author':'Author 5','category':'None' },
    {'title': 'Title Six','author':'Author 2','category':'fiction' }
]
@app.get("/books")
async def read_all_books():
    return BOOKS
 
@app.get("/books/{book_title}")
async def read_all_books(book_title: str):
    for book in BOOKS:
        if book.get('title').casefold()==book_title.casefold():
            return book
 
@app.get("/books/")
async def read_category_by_query(category: str):
    books_to_return=[]
    for book in BOOKS:
        if book.get('category').casefold()==category.casefold():
            books_to_return.append(book)
    return books_to_return
 
@app.get("/books/{author}/")
async def read_author_category_by_query(author: str, category: str):
    books_to_return=[]
    for book in BOOKS:
        if book.get('author').casefold()==author.casefold() and \
                book.get('category').casefold()==category.casefold():
            books_to_return.append(book)
    return books_to_return
 
@app.post("/books/create_book")
async def create_book(new_book=Body()):
    BOOKS.append(new_book)
 
@app.put("/books/update_book")
async def update_book(book_update=Body()):
    for book in BOOKS:
        if book.get('title', '').casefold() == book_update.get('title', '').casefold():
            book.update(book_update)
 
@app.delete("/books/delete_book/{book_detail}")
async def delete_book(book_detail: str):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title', '').casefold() == book_detail.casefold():
            BOOKS.pop(i)
            break
 
@app.get("/books/find/{author}")
async def get_books_by_author(author: str):
    books=[]
    for book in BOOKS:
        if book.get('author','').casefold()==author.casefold():
            books.append(book)
    return books
 
'''
A BETTER and EFFICIENT CODE FOR DELETE
 
@app.delete("/books/delete_book/{title}")
async def delete_book(title: str):
    for i, book in enumerate(BOOKS):
        if book.get('title', '').casefold() == title.casefold():
            deleted_book = BOOKS.pop(i)
            return {"message": "Book deleted successfully", "deleted_book": deleted_book}
 
    raise HTTPException(status_code=404, detail="Book not found")
    '''
