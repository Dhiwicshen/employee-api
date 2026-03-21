# 👨‍💼 Employee REST API

A production-ready REST API for Employee Management built with **Python**, **Flask**, **SQLAlchemy ORM**, and **PostgreSQL**. Features full CRUD operations, database migrations, and modular Blueprint architecture.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Flask](https://img.shields.io/badge/Flask-3.0-green)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-orange)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-blue)

---

## 📌 Overview

This project demonstrates a clean REST API implementation using Flask and SQLAlchemy ORM. It follows modular design principles using Flask Blueprints, supports database migrations with Flask-Migrate, and implements all standard CRUD operations for employee records.

---

## 🏗️ Architecture

```
Client Request
      ↓
Flask Blueprint Routes (routes.py)
      ↓
SQLAlchemy ORM Models (models.py)
      ↓
PostgreSQL / SQLite Database
```

---

## 🚀 Tech Stack

| Layer | Technology |
|---|---|
| Framework | Flask + Flask Blueprint |
| ORM | SQLAlchemy |
| Database | PostgreSQL (prod) / SQLite (dev) |
| Migrations | Flask-Migrate (Alembic) |
| Config | Environment-based config (config.py) |

---

## 📁 Project Structure

```
employee-api/
├── app.py              # App factory & entry point
├── models.py           # SQLAlchemy Employee model
├── routes.py           # Flask Blueprint CRUD routes
├── config.py           # Environment configuration
├── migrations/         # Alembic migration files
├── requirements.txt    # Python dependencies
└── README.md
```

---

## ⚙️ Setup & Run

### 1. Clone the repository

```bash
git clone https://github.com/Dhiwicshen/employee-api.git
cd employee-api
```

### 2. Create virtual environment

```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
# venv\Scripts\activate         # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run database migrations

```bash
flask db upgrade
```

### 5. Start the API

```bash
python app.py
# API runs at http://localhost:5000
```

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/employees` | Get all employees |
| GET | `/employees/<id>` | Get employee by ID |
| POST | `/employees` | Create new employee |
| PUT | `/employees/<id>` | Update employee |
| DELETE | `/employees/<id>` | Delete employee |

### Example — Create Employee

```bash
POST /employees
Content-Type: application/json

{
  "name": "Dhiwicshen",
  "email": "dhiwic467@gmail.com",
  "department": "Engineering",
  "salary": 800000
}
```

### Example — Response

```json
{
  "id": 1,
  "name": "Dhiwicshen",
  "email": "dhiwic467@gmail.com",
  "department": "Engineering",
  "salary": 800000,
  "created_at": "2026-03-05T10:00:00"
}
```

---

## 🔮 Future Improvements

- [ ] JWT Authentication
- [ ] Role-Based Access Control (RBAC)
- [ ] Docker containerisation
- [ ] GitHub Actions CI/CD pipeline
- [ ] Pagination for list endpoints
- [ ] Search and filter employees

---

## 👤 Author

**Dhiwicshen Muthukumar**
GitHub: [@Dhiwicshen](https://github.com/Dhiwicshen)
LinkedIn: [linkedin.com/in/dhiwicshen-muthukumar-0190741b6](https://linkedin.com/in/dhiwicshen-muthukumar-0190741b6)
