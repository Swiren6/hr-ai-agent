import pytest

from app.security import create_access_token


@pytest.fixture
def client(client, user):
    client.headers["Authorization"] = f"Bearer {create_access_token(user.id)}"
    return client


def employee_data(department_id, **changes):
    data = {
        "first_name": "Amira",
        "last_name": "Ben Salah",
        "civility": "Mme",
        "email": "amira.test@example.com",
        "phone": "+21620000000",
        "hire_date": "2026-01-05",
        "job_title": "Développeuse",
        "salary": "1850.500",
        "department_id": department_id,
    }
    return data | changes


def test_create_employee(client, department):
    response = client.post("/employees", json=employee_data(department.id))

    assert response.status_code == 201
    assert response.json()["email"] == "amira.test@example.com"
    assert "salary" not in response.json()


def test_duplicate_email_is_refused(client, department):
    client.post("/employees", json=employee_data(department.id))
    response = client.post(
        "/employees",
        json=employee_data(department.id, email="AMIRA.TEST@example.com"),
    )
    assert response.status_code == 409
    assert response.json() == {"detail": "Cet e-mail est déjà utilisé"}


def test_invalid_email_is_refused(client, department):
    response = client.post("/employees", json=employee_data(department.id, email="invalid-email"))

    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "email"]


def test_unknown_department_is_refused(client):
    response = client.post("/employees", json=employee_data(department_id=999))

    assert response.status_code == 404
    assert response.json() == {"detail": "Département introuvable"}


def test_update_changes_only_the_sent_fields(client, department):
    employee = client.post("/employees", json=employee_data(department.id)).json()

    response = client.patch(f"/employees/{employee['id']}", json={"job_title": "Lead"})

    assert response.status_code == 200
    assert response.json() == employee | {"job_title": "Lead"}

def test_archived_employee_is_kept_but_not_listed(client, department):
    employee = client.post("/employees", json=employee_data(department.id)).json()

    response = client.post(f"/employees/{employee['id']}/archive")

    assert response.status_code == 200
    assert response.json()["archived_at"] is not None

    listed_ids = [item["id"] for item in client.get("/employees").json()]
    assert employee["id"] not in listed_ids

    assert client.get(f"/employees/{employee['id']}").status_code == 200


def test_archiving_twice_keeps_the_first_date(client, department):
    employee = client.post("/employees", json=employee_data(department.id)).json()

    response1 = client.post(f"/employees/{employee['id']}/archive")
    archived_at_1 = response1.json()["archived_at"]

    response2 = client.post(f"/employees/{employee['id']}/archive")
    archived_at_2 = response2.json()["archived_at"]

    assert archived_at_1 == archived_at_2