from fastapi import APIRouter, Query, Response
from models.employee_model import Employee
from controllers.employee_controller import (
    create_employee_controller,
    get_employee_controller,
    delete_employee_controller,
    get_employees_id_controller,
    get_employees_by_leave_type_controller,
    update_leave_status_controller,
)

employeeRouter = APIRouter(
    prefix="/leaves",
    tags=["leave requests"]
)


@employeeRouter.post("")
def create_employee(employee: Employee, response: Response):
    return create_employee_controller(employee, response)


@employeeRouter.get("")
def get_employees(
    response: Response,
    leave_type: str | None = Query(default=None),
):
    if leave_type:
        return get_employees_by_leave_type_controller(leave_type, response)
    return get_employee_controller(response)


@employeeRouter.get("/{request_id}")
def get_employee(request_id: int, response: Response):
    return get_employees_id_controller(request_id, response)


@employeeRouter.patch("/{request_id}/status")
def update_leave_status(
    request_id: int,
    status: str,
    response: Response,
):
    if status not in ("approved", "rejected"):
        response.status_code = 400
        return {
            "isSuccess": False,
            "message": "Status must be 'approved' or 'rejected'",
        }
    return update_leave_status_controller(request_id, status, response)


@employeeRouter.delete("/{request_id}")
def delete_employee(request_id: int, response: Response):
    return delete_employee_controller(request_id, response)