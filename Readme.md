# PurchaseHub – Purchase Management System

**A RESTful Purchase Management Application built with Python, FastAPI and MySQL.**

## 📌 Project Overview

**PurchaseHub** is a purchase management application developed using Python and FastAPI, with MySQL as the backend database.

The application provides RESTful APIs to manage purchase records efficiently. Users can add new purchases, retrieve existing records, update purchase statuses, delete unwanted records, and calculate total purchase amounts.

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
| `p_type` | VARCHAR | Category or type of purchase |
| `p_amount` | INT | Purchase amount |
| `p_status` | VARCHAR | Current status of the purchase |

## 🔗 API Endpoints

PurchaseHub provides the following RESTful API operations:

### 1. GET – Retrieve All Purchases

**Endpoint:** `/purchase`

- Fetch all purchase records from the `Shopping` table.
- Retrieve records using SQL SELECT query.
- Return purchase details in JSON format.

### 2. POST – Add New Purchase

**Endpoint:** `/addpurchase`

- Add a new purchase record to the database.
- Accept purchase ID, name, type, amount and status.
- Validate incoming request data using Pydantic models.
- Insert the new record into the `Shopping` table.

### 3. PUT – Update Purchase Status

**Endpoint:** `/Updatepurchase`

- Update the status of an existing purchase.
- Identify the record using its unique `p_id`.
- Modify the purchase status using an SQL UPDATE query.

### 4. DELETE – Remove Purchase

**Endpoint:** `/Deletepurchase`

- Delete an unwanted purchase record.
- Identify the record using its unique `p_id`.
- Remove the selected record using an SQL DELETE query.

### 5. GET – Calculate Total Purchase Amount

**Endpoint:** `/Total`

- Calculate the total amount of all purchase records.
- Use the SQL aggregate function `SUM()` on the `p_amount` column.
- Return the calculated total purchase amount.

### 6. GET – Home Page

**Endpoint:** `/`

- Serve the application's frontend HTML page.
- Use FastAPI `FileResponse` to return the HTML file.
- Serve static assets using FastAPI `StaticFiles`.

## ⚙️ Tech Stack

- **Programming Language:** Python
- **Backend Framework:** FastAPI
- **Database:** MySQL
- **Database Connectivity:** PyMySQL
- **Data Validation:** Pydantic
- **API Testing:** Swagger UI and Postman
- **Frontend:** HTML, CSS and JavaScript
- **Unit Testing:** Pytest
- **API Architecture:** RESTful APIs

## 📁 Project Structure

```text
PurchaseHub/
│
├── main.py              # FastAPI application and API endpoints
├── database.py          # MySQL database connection
├── models.py            # Pydantic request models
├── test_main.py         # API unit test cases
│
├── static/
│   ├── index.html       # Frontend home page
│   ├── style