from flask import Blueprint, request, jsonify
from models import db, Employee

employee_bp = Blueprint("employee", __name__)

# Create employee
@employee_bp.route("/employees", methods=["POST"])
def add_employee():
    data = request.get_json()
    new_emp = Employee(
        name=data["name"],
        department=data["department"],
        salary=data["salary"],
        email=data["email"]
    )
    db.session.add(new_emp)
    db.session.commit()
    return jsonify({"message": "Employee added successfully"}), 201

# Get all employees
@employee_bp.route("/employees", methods=["GET"])
def get_employees():
    employees = Employee.query.all()
    return jsonify([emp.to_dict() for emp in employees])

# Get single employee by ID
@employee_bp.route("/employees/<int:id>", methods=["GET"])
def get_employee(id):
    emp = Employee.query.get_or_404(id)
    return jsonify(emp.to_dict())

# Update employee
@employee_bp.route("/employees/<int:id>", methods=["PUT"])
def update_employee(id):
    emp = Employee.query.get_or_404(id)
    data = request.get_json()
    emp.name = data.get("name", emp.name)
    emp.department = data.get("department", emp.department)
    emp.salary = data.get("salary", emp.salary)
    emp.email = data.get("email", emp.email)
    db.session.commit()
    return jsonify({"message": "Employee updated successfully"})

# Delete employee
@employee_bp.route("/employees/<int:id>", methods=["DELETE"])
def delete_employee(id):
    emp = Employee.query.get_or_404(id)
    db.session.delete(emp)
    db.session.commit()
    return jsonify({"message": "Employee deleted successfully"})