from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import DateTime, ForeignKey, Numeric, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Department(Base):
    __tablename__ = "departments"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True)

class Employee(Base):
    __tablename__ = "employees"

    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String(100))
    last_name: Mapped[str] = mapped_column(String(100))
    civility: Mapped[str | None] = mapped_column(String(10))
    email: Mapped[str] = mapped_column(String(255), unique=True)
    phone: Mapped[str | None] = mapped_column(String(20))
    hire_date: Mapped[date]
    job_title: Mapped[str] = mapped_column(String(100))
    salary: Mapped[Decimal | None] = mapped_column(Numeric(10, 3))
    department_id: Mapped[int] = mapped_column(ForeignKey("departments.id"))
    archived_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))