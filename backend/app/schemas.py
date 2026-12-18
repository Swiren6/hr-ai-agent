from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class EmployeeCreate(BaseModel):
    first_name: str = Field(min_length=1, max_length=100)
    last_name: str = Field(min_length=1, max_length=100)
    civility: str | None = Field(default=None, max_length=10)
    email: EmailStr
    phone: str | None = Field(default=None, max_length=20)
    hire_date: date
    job_title: str = Field(min_length=1, max_length=100)
    salary: Decimal | None = Field(default=None, gt=0, max_digits=10, decimal_places=3)
    department_id: int


class EmployeeRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    first_name: str
    last_name: str
    civility: str | None
    email: EmailStr
    phone: str | None
    hire_date: date
    job_title: str
    department_id: int
    archived_at: datetime | None


class EmployeeUpdate(BaseModel):
    first_name: str = Field(default=None, min_length=1, max_length=100)
    last_name: str = Field(default=None, min_length=1, max_length=100)
    civility: str | None = Field(default=None, max_length=10)
    phone: str | None = Field(default=None, max_length=20)
    job_title: str = Field(default=None, min_length=1, max_length=100)
    salary: Decimal | None = Field(default=None, gt=0, max_digits=10, decimal_places=3)
    department_id: int = Field(default=None)


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"