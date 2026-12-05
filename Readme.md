# PurchaseHub – Purchase Management System

A RESTful Purchase Management Application built using **Python, FastAPI and MySQL**.

## 📌 Project Overview

PurchaseHub is a purchase management application developed using Python and FastAPI, with MySQL as the backend database.

The application provides RESTful APIs to manage purchase records efficiently. Users can add new purchases, retrieve existing records, update purchase statuses, delete records, and calculate total purchase amounts.

It also includes a simple frontend interface served using FastAPI.

## 🗄️ Database Design

- **Database:** MySQL
- **Database Name:** `Purchase`
- **Table Name:** `Shopping`

### Table Schema

| Column Name | Data Type | Description |
|---|---|---|
| `p_id` | INT | Unique ID for each purchase |
| `p_name` | VARCHAR | Name of the purchase item |
| `p_type` | VARCHAR | Category of purchase |
| `p_amount` | INT | Purchase amount |
| `p_status` | VARCHAR | Current purchase status |

## 🔗 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/purchase` | Retrieve all purchase records |
| POST | `/addpurchase` | Add a new purchase |
| PUT | `/Updatepurchase` | Update purchase status |
| DELETE | `/Deletepurchase` | Delete a purchase using ID |
| GET | `/Total` | Calculate total purchase amount |
| GET | `/` | Display frontend home page |

## ⚙️ Tech Stack

- **Programming Language:** Python
- **Backend Framework:** FastAPI
- **Database:** MySQL
- **Database Connectivity:** PyMySQL
- **Data Validation:** Pydantic
- **API Testing:** Swagger UI and Postman
- **Unit Testing:** Pytest
- **Logging:** Python Logging Module
- **Frontend:** HTML, CSS and JavaScript
- **API Architecture:** RESTful APIs

## 📝 Logging

- Implemented centralized logging configuration in `logger.py`.
- Stored application logs in `logs/purchase.log`.
- Used `logger.info()` to track API requests and successful database operations.
- Used `logger.exception()` to capture exceptions with detailed tracebacks.
- Added logging for database connection and CRUD operations.

## 📁 Project Structure

```text
PurchaseHub/
│
├── main.py
├── database.py
├── models.py
├── logger.py
├── requirement.txt
├── test_main.py
│
├── logs/
│   └── purchase.log
│
├── static/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
└── README.md
```

## 🚀 How to Run the Project

### 1. Clone the Repository

```bash
git clone <your-repository-url>
```

### 2. Navigate to Project Directory

```bash
cd PurchaseHub
```

### 3. Create Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate
```

### 5. Install Required Dependencies

```bash
pip install -r requirement.txt
```

### 6. Run the FastAPI Application

```bash
uvicorn main:app --reload
```

### 7. Access the Application

- **Frontend:** http://127.0.0.1:8000/
- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

## 🧪 Run Unit Tests

To execute the unit test cases using Pytest:

```bash
pytest -v
```

The `-v` option displays detailed test results, including individual test case names and their execution status.

## ✨ Key Features

- Complete CRUD operations for purchase records.
- MySQL database integration using PyMySQL.
- Request data validation using Pydantic.
- Centralized application logging.
- Exception handling and error tracking.
- Unit testing using Pytest.
- Interactive API documentation using Swagger UI.
- Simple frontend interface using HTML, CSS and JavaScript.
