from app.security import read_access_token


def login(client, email="amira.test@example.com", password="motdepasse-test"):
    return client.post("/auth/login", data={"username": email, "password": password})


def test_login_returns_a_token(client, user):
    response = login(client)

    assert response.status_code == 200
    assert read_access_token(response.json()["access_token"]) == user.id


def test_wrong_password_is_refused(client, user):
    response = login(client, password="mauvais-mot-de-passe")

    assert response.status_code == 401


def test_archived_employee_cannot_login(client, user):
    client.post(f"/employees/{user.employee_id}/archive")

    response = login(client)

    assert response.status_code == 401