# 📊 Finance Data Processing and Access Control Backend

## 📌 Overview

This project is a backend system for a finance dashboard that manages financial records and user access based on roles. The system provides APIs for authentication, financial record management, and dashboard analytics.

Role-based access control ensures that users can only perform actions permitted by their role.

---

## 🚀 Features

* User Registration and Login
* JWT Authentication
* Role-Based Access Control
* Financial Records CRUD Operations
* Filtering Records (type, category, date)
* Dashboard Summary (income, expense, balance)
* Category-wise Analytics
* Recent Activity
* Input Validation
* MySQL Database Persistence

---

## 👤 User Roles

| Role    | role_id | Permissions              |
| ------- | ------- | ------------------------ |
| Viewer  | 1       | View records             |
| Analyst | 2       | View records + Dashboard |
| Admin   | 3       | Full access              |

---

## 🛠️ Tech Stack

* Python
* Flask
* MySQL
* Flask-JWT-Extended
* Flask-MySQLdb

---

## 📂 Project Structure

```
finance-backend/
│
├── app.py
├── auth.py
├── records.py
├── dashboard.py
├── middleware.py
├── config.py
├── extensions.py
├── requirements.txt
└── README.md
```

---

## 🗄️ Database Setup

```sql
CREATE DATABASE fin_db;
USE fin_db;

CREATE TABLE roles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50)
);

INSERT INTO roles (name) VALUES ('viewer'), ('analyst'), ('admin');

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    password VARCHAR(100),
    role_id INT,
    status VARCHAR(20),
    FOREIGN KEY (role_id) REFERENCES roles(id)
);

CREATE TABLE records (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    amount FLOAT,
    type VARCHAR(20),
    category VARCHAR(50),
    date DATE,
    notes TEXT,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

---

## 🔐 Authentication APIs

### Register

POST `/register`

```json
{
"name":"Divya",
"email":"divya@gmail.com",
"password":"123",
"role_id":3
}
```

### Login

POST `/login`

```json
{
"email":"divya@gmail.com",
"password":"123"
}
```

Response:

```json
{
"token":"JWT_TOKEN",
"role_id":3
}
```

---

## 💰 Records APIs

### Create Record (Admin)

POST `/records`

```json
{
"amount":50000,
"type":"income",
"category":"salary",
"date":"2026-04-03",
"notes":"April salary"
}
```

### Get Records

GET `/records`

### Filter Records

GET `/records?type=income`
GET `/records?category=salary`
GET `/records?date=2026-04-03`

### Update Record

PUT `/records/{id}`

### Delete Record

DELETE `/records/{id}`

---

## 📊 Dashboard APIs

### Summary

GET `/dashboard`

### Category-wise Summary

GET `/dashboard/category`

### Recent Activity

GET `/dashboard/recent`

Example Response:

```json
{
"total_income":50000,
"total_expense":2000,
"net_balance":48000
}
```

---

## 🔐 Authorization

All protected APIs require header:

```
Authorization: Bearer <token>
```

---

## ▶️ Setup Instructions

1. Install dependencies

```
pip install -r requirements.txt
```

2. Configure database in `config.py`

3. Run application
python app.py

Server runs at:
http://127.0.0.1:5000
