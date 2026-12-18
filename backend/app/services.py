from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Department, Employee
from app.schemas import EmployeeCreate


class EmailAlreadyUsed(Exception):
    pass


class DepartmentNotFound(Exception):
    pass


def create_employee(session: Session, data: EmployeeCreate) -> Employee:
    email = data.email.lower()

    if session.scalar(select(Employee).where(Employee.email == email)):
        raise EmailAlreadyUsed
    if session.get(Department, data.department_id) is None:
        raise DepartmentNotFound

    employee = Employee(**data.model_dump(exclude={"email"}), email=email)
    session.add(employee)
    session.commit()
    return employee