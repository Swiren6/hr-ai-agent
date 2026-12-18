import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session
from datetime import date
from app.database import engine, get_session
from app.main import app
from app.models import Department, Employee, Role, User
from app.security import hash_password

@pytest.fixture
def session():
    with engine.connect() as connection:
        transaction = connection.begin()
        with Session(connection, join_transaction_mode="create_savepoint") as session:
            yield session
        transaction.rollback()


@pytest.fixture
def client(session):
    app.dependency_overrides[get_session] = lambda: session
    yield TestClient(app)
    app.dependency_overrides.clear()


@pytest.fixture
def department(session):
    department = Department(name="Département de test")
    session.add(department)
    session.commit()
    return department


@pytest.fixture
def user(session, department):
    employee = Employee(
        first_name="Amira",
        last_name="Ben Salah",
        email="rh.test@example.com",
        hire_date=date(2026, 1, 5),
        job_title="Développeuse",
        department_id=department.id,
    )
    user = User(
        employee=employee,
        hashed_password=hash_password("motdepasse-test"),
        role=Role.HR,
    )
    session.add(user)
    session.commit()
    return user