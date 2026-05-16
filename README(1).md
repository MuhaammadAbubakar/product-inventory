# 📦 Product Inventory System — FastAPI + MySQL

A full backend REST API built with **FastAPI** and **MySQL** for managing product inventory.

## 🗂️ Project Structure

```
product-inventory/
├── main.py           # FastAPI app & all routes
├── database.py       # MySQL connection & session
├── models.py         # SQLAlchemy database models
├── schemas.py        # Pydantic request/response schemas
├── crud.py           # Database CRUD operations
├── requirements.txt  # Dependencies
└── README.md         # Documentation
```

## 🚀 How to Run

```bash
# 1. Clone the repo
git clone https://github.com/MuhaammadAbubakar/product-inventory.git
cd product-inventory

# 2. Install dependencies
pip install -r requirements.txt

# 3. Create MySQL database
# Open MySQL and run:
CREATE DATABASE inventory_db;

# 4. Configure database in database.py
# Set your MYSQL_USER, MYSQL_PASSWORD

# 5. Run the server
uvicorn main:app --reload
```

## 🌐 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Welcome message |
| POST | `/products/` | Add new product |
| GET | `/products/` | Get all products |
| GET | `/products/{id}` | Get product by ID |
| PUT | `/products/{id}` | Update product |
| DELETE | `/products/{id}` | Delete product |

## 🔍 Query Parameters (GET /products/)

| Parameter | Type | Description |
|-----------|------|-------------|
| skip | int | Pagination offset |
| limit | int | Max results |
| category | str | Filter by category |
| search | str | Search by name/description |

## 📖 API Docs

Visit: `http://127.0.0.1:8000/docs`

## 🛠️ Tech Stack

- Python 3.10+
- FastAPI
- MySQL
- SQLAlchemy (ORM)
- PyMySQL (MySQL driver)
- Pydantic (Data validation)
- Uvicorn (ASGI server)

## 👤 Author

Muhammad Abubakar — Virtual University of Pakistan  
Student ID: bc240422056  
GitHub: https://github.com/MuhaammadAbubakar
