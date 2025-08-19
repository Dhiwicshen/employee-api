# Employee API

A Flask-based REST API for CRUD operations on employee data using SQLite and SQLAlchemy.

## Features
- Create, read, update, delete employee records
- SQLite local DB via SQLAlchemy
- Migrations using Flask-Migrate
- Modular design with Flask Blueprint

## Setup

```bash
git clone https://github.com/Dhiwicshen/employee-api.git
cd employee-api
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
flask db upgrade
python app.py
