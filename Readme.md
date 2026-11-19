# Things to Purchase – Purchase Management API #Created by Rajat

## 📌 Project Overview

**Things to Purchase** is a simple purchase management application built using Python and FastAPI, with DuckDB as the database.

The application allows users to manage their purchase records through RESTful APIs. Users can add new purchases, retrieve existing records, update purchase statuses, and delete incorrect records.

## 🗄️ Database Design

**Database:** DuckDB  
**Database Name:** `shopping.db`  
**Table Name:** `Purchase`

### Table Schema

| Column Name | Description |
|---|---|
| `p_id` | Unique ID for each purchase |
| `p_name` | Name of the item |
| `p_type` | Category or type of purchase |
| `p_amount` | Purchase amount |
| `p_status` | Current status of the purchase |

## 🔗 API Endpoints

The application provides the following RESTful API operations:

### 1. GET – Retrieve Purchases

- Fetch all purchase records from the `Purchase` table.
- Display the retrieved records in a list.
- Allow users to view their existing purchase details.

### 2. POST – Add New Purchase

- Add a new purchase record to the database.
- Accept purchase details such as name, type, amount, and status.
- Store the new record in the `Purchase` table.

### 3. PUT/PATCH – Update Purchase Status

- Update the status of an existing purchase record.
- Identify the record using its unique `p_id`.
- Modify the purchase status without affecting other records when using PATCH.

### 4. DELETE – Remove Purchase

- Delete an incorrect or unwanted purchase record.
- Identify the record using its unique `p_id`.
- Remove the selected record from the database.

## ⚙️ Tech Stack

- **Programming Language:** Python
- **Backend Framework:** FastAPI
- **Database:** DuckDB
- **API Architecture:** RESTful APIs

## 🎯 Project Objectives

- Understand REST API development using FastAPI.
- Learn database connectivity and CRUD operations using DuckDB.
- Implement GET, POST, PUT/PATCH, and DELETE methods.
- Build a simple and structured purchase management system.

## 🚀 Future Enhancements

- Add input validation and error handling.
- Implement search and filtering functionality.
- Add purchase categories and spending summaries.
- Build a simple frontend to display and manage purchases.</Writing
