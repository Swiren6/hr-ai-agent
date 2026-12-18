import pytest

from app.models import Role
from app.security import create_access_token


@pytest.fixture
def employee_client(client, user, session):
    user.role = Role.EMPLOYEE
    session.commit()
    client.headers["Authorization"] = f"Bearer {create_access_token(user.id)}"
    return client


def test_employee_cannot_update(employee_client, user):
    response = employee_client.patch(
        f"/employees/{user.employee_id}", json={"job_title": "Directrice"}
    )

    assert response.status_code == 403


def test_employee_cannot_list(employee_client):
    response = employee_client.get("/employees/")

    assert response.status_code == 403


def test_employee_cannot_archive(employee_client, user):
    response = employee_client.post(f"/employees/{user.employee_id}/archive")

    assert response.status_code == 403
# Exercice 3: un employé peut lire sa propre fiche, mais pas celle des autres

def test_employee_can_read_own_record(employee_client, user):
    response = employee_client.get(f"/employees/{user.employee_id}")

    assert response.status_code == 200
    assert response.json()["id"] == user.employee_id


def test_employee_cannot_read_another_record(employee_client, session, department):
    # Préparer : un autre employé, bien réel
    other_employee = Employee(
        first_name="Autre",
        last_name="Employé",
        email="autre.employe@example.com",
        hire_date=date(2023, 1, 1),
        job_title="Comptable",
        department_id=department.id,
    )
    session.add(other_employee)
    session.commit()

    # Agir
    response = employee_client.get(f"/employees/{other_employee.id}")

    # Vérifier
    assert response.status_code == 403
