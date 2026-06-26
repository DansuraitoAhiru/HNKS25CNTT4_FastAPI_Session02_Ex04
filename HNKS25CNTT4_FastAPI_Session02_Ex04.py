from fastapi import FastAPI
app = FastAPI()

books = books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20}
]

@app.get("/books/low-stock")
def get_books():
    low_stock_books = []

    for book in books:
        if not "quantity" in book:
            continue

        if book["quantity"] < 0:
            continue
        
        elif book["quantity"] <=5:
            low_stock_books.append(book)

    # List comprehension: 
    # low_stock_books = [book for book in books if "quantity" in book and not book["quantity"] < 0 and book["quantity"] <= 5]

    if not low_stock_books:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }
    
    return {
        "message": "Danh sách sách sắp hết hàng",
        "data": low_stock_books
    }