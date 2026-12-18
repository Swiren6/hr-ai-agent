from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models import Department, Employee, Role, User
from app.schemas import EmployeeCreate, EmployeeUpdate
from app.security import verify_password


class EmailAlreadyUsed(Exception):
    pass


class DepartmentNotFound(Exception):
    pass


class EmployeeNotFound(Exception):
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


def list_employees(session: Session) -> list[Employee]:
    query = (
        select(Employee)
        .where(Employee.archived_at.is_(None))
        .order_by(Employee.last_name, Employee.first_name)
    )
    return list(session.scalars(query))


def get_employee(session: Session, employee_id: int) -> Employee:
    employee = session.get(Employee, employee_id)
    if employee is None:
        raise EmployeeNotFound
    return employee


def update_employee(session: Session, employee_id: int, data: EmployeeUpdate) -> Employee:
    employee = get_employee(session, employee_id)
    changes = data.model_dump(exclude_unset=True)

    if "department_id" in changes and session.get(Department, changes["department_id"]) is None:
        raise DepartmentNotFound

    for field, value in changes.items():
        setattr(employee, field, value)
    session.commit()
    return employee


def archive_employee(session: Session, employee_id: int) -> Employee:
    employee = get_employee(session, employee_id)
    if employee.archived_at is None:
        employee.archived_at = datetime.now(UTC)
        session.commit()
    return employee


class InvalidCredentials(Exception):
    pass


def authenticate(session: Session, email: str, password: str) -> User:
    query = (
        select(User)
        .join(User.employee)
        .where(Employee.email == email.lower(), Employee.archived_at.is_(None))
    )
    user = session.scalar(query)

    if user is None or not verify_password(password, user.hashed_password):
        raise InvalidCredentials
    return user


def can_view_employee(user: User, employee_id: int) -> bool:
    return user.role == Role.HR or user.employee_id == employee_id