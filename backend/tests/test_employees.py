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
    response = client.post("/employees", json=employee_data(department.id))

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
