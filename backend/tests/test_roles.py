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