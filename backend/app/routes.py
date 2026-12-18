from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import services
from app.auth import require_hr
from app.database import get_session
from app.models import Employee
from app.schemas import EmployeeCreate, EmployeeRead, EmployeeUpdate

router = APIRouter(prefix="/employees", tags=["employees"])

SessionDep = Annotated[Session, Depends(get_session)]
HR_ONLY = [Depends(require_hr)]


@router.post("", response_model=EmployeeRead, status_code=201, dependencies=HR_ONLY)
def create_employee(data: EmployeeCreate, session: SessionDep) -> Employee:
    try:
        return services.create_employee(session, data)
    except services.EmailAlreadyUsed:
        raise HTTPException(status_code=409, detail="Cet e-mail est déjà utilisé")
    except services.DepartmentNotFound:
        raise HTTPException(status_code=404, detail="Département introuvable")


@router.get("", response_model=list[EmployeeRead], dependencies=HR_ONLY)
def list_employees(session: SessionDep) -> list[Employee]:
    return services.list_employees(session)


@router.get("/{employee_id}", response_model=EmployeeRead)
def get_employee(employee_id: int, session: SessionDep) -> Employee:
    try:
        return services.get_employee(session, employee_id)
    except services.EmployeeNotFound:
        raise HTTPException(status_code=404, detail="Employé introuvable")


@router.patch("/{employee_id}", response_model=EmployeeRead, dependencies=HR_ONLY)
def update_employee(employee_id: int, data: EmployeeUpdate, session: SessionDep) -> Employee:
    try:
        return services.update_employee(session, employee_id, data)
    except services.EmployeeNotFound:
        raise HTTPException(status_code=404, detail="Employé introuvable")
    except services.DepartmentNotFound:
        raise HTTPException(status_code=404, detail="Département introuvable")


@router.post("/{employee_id}/archive", response_model=EmployeeRead, dependencies=HR_ONLY)
def archive_employee(employee_id: int, session: SessionDep) -> Employee:
    try:
        return services.archive_employee(session, employee_id)
    except services.EmployeeNotFound:
        raise HTTPException(status_code=404, detail="Employé introuvable")
