from typing import Literal

from fastapi import Response
from models.employee_model import Employee

employees = []
id = 0


def create_employee_controller(employee: Employee, response: Response):
    global id
    id += 1
    employee.id = id
    employees.append(employee)
    response.status_code = 201
    return {
        "isSuccess": True,
        "message": "Leave request created successfully",
        "employee": employee,
    }


def get_employees_id_controller(employeeid: int, response: Response):
    try:
        response.status_code = 200
        for employee in employees:
            if employee.request_id == employeeid:
                return {"isSuccess": True, "employee": employee}

        response.status_code = 404
        return {"isSuccess": False, "message": "employee not found"}
    except Exception as e:
        print(e)
        response.status_code = 500
        return {"isSuccess": False, "message": str(e)}


def get_employee_controller(response: Response):
    response.status_code = 200
    return {
        "isSuccess": True,
        "message": "Leave requests displayed successfully",
        "employees": employees,
    }


def get_employees_by_leave_type_controller(
    leave_type: str, response: Response
):
    response.status_code = 200
    matching_employees = [
        employee
        for employee in employees
        if employee.leave_type.lower() == leave_type.lower()
    ]
    return {
        "isSuccess": True,
        "employees": matching_employees,
    }


def update_leave_status_controller(
    employeeid: int,
    status: Literal["approved", "rejected"],
    response: Response,
):
    for employee in employees:
        if employee.request_id == employeeid:
            employee.status = status
            response.status_code = 200
            return {
                "isSuccess": True,
                "message": f"Leave request {status}",
                "employee": employee,
            }

    response.status_code = 404
    return {"isSuccess": False, "message": "Leave request not found"}


def delete_employee_controller(employeeid: int, response: Response):
    try:
        response.status_code = 200
        for employee in employees:
            if employee.request_id == employeeid:
                employees.remove(employee)
                return {
                    "isSuccess": True,
                    "message": "Leave request deleted successfully",
                    "employee": employee,
                }

        response.status_code = 404
        return {"isSuccess": False, "message": "employee not found"}
    except Exception as e:
        response.status_code = 500
        return {"isSuccess": False, "message": str(e)}