from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import services
from app.database import get_session
from app.models import Employee
from app.schemas import EmployeeCreate, EmployeeRead

router = APIRouter(prefix="/employees", tags=["employees"])

SessionDep = Annotated[Session, Depends(get_session)]


@router.post("", response_model=EmployeeRead, status_code=201)
def create_employee(data: EmployeeCreate, session: SessionDep) -> Employee:
    try:
        return services.create_employee(session, data)
    except services.EmailAlreadyUsed:
        raise HTTPException(status_code=409, detail="Cet e-mail est déjà utilisé")
    except services.DepartmentNotFound:
        raise HTTPException(status_code=404, detail="Département introuvable")