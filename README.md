***

# 📚 FastAPI Book API

A simple RESTful API built with **FastAPI** that allows you to create, read, update, and delete books.  
This project is designed for learning and demonstrates core FastAPI concepts such as routing, validation, and response models.

***

## 🚀 Features

* ✅ CRUD operations (Create, Read, Update, Delete)
* ✅ Data validation with **Pydantic**
* ✅ Query filtering (by rating and published date)
* ✅ Proper REST API design
* ✅ Automatic API documentation with Swagger

***

## 🛠️ Tech Stack

* **FastAPI**
* **Pydantic**
* **Uvicorn**
* **Python 3.10+**

***

## 📂 Project Structure

```
.
├── main.py
├── requirements.txt
└── README.md
```

***

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/felixjunious/fastapi-book-api.git
cd fastapi-book-api
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate      # Linux / macOS
venv\Scripts\activate         # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

***

## ▶️ Running the API

```bash
uvicorn main:app --reload
```

The API will be available at:

* 👉 <http://127.0.0.1:8000>
* 👉 Swagger Docs: <http://127.0.0.1:8000/docs>
* 👉 ReDoc: <http://127.0.0.1:8000/redoc>

***

## 📌 API Endpoints

### 🔍 Get all books (with optional filters)

```
GET /books
```

Query parameters:

* `rating` (optional)
* `published_date` (optional)

Example:

```
/books?rating=5
/books?published_date=2025
```

***

### 🔍 Get a single book

```
GET /books/{book_id}
```

***

### ➕ Create a book

```
POST /books
```

Example request body:

```json
{
  "title": "New Book",
  "author": "John Doe",
  "description": "A great book",
  "rating": 5,
  "published_date": 2028
}
```

***

### ✏️ Update a book

```
PUT /books/{book_id}
```

***

### ❌ Delete a book

```
DELETE /books/{book_id}
```

***

## 🧠 Key Concepts Demonstrated

* ✅ **Pydantic models** for request and response validation
* ✅ **response\_model** for enforcing API response structure
* ✅ **Query & Path parameters**
* ✅ **HTTPException** for proper error handling
* ✅ Clean and RESTful API design

***

## ⚠️ Notes

* This project uses **in-memory storage** (a Python list)
* Data will reset when the server restarts
* Not intended for production use (yet)

***

## 🚀 Future Improvements

* 🔹 Connect to a real database (SQLite / PostgreSQL)
* 🔹 Add authentication (JWT)
* 🔹 Implement pagination
* 🔹 Add automated tests (pytest)
* 🔹 Dockerize the application

***

## 👨‍💻 Goal

Created as a learning project to understand FastAPI fundamentals.

***

## 📄 License

This project is open-source and free to use.

***

