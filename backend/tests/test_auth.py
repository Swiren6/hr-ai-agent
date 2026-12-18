from datetime import UTC, datetime, timedelta

from app.security import create_access_token, read_access_token


def login(client, email="rh.test@example.com", password="motdepasse-test"):
    return client.post("/auth/login", data={"username": email, "password": password})


def test_login_returns_a_token(client, user):
    response = login(client)

    assert response.status_code == 200
    assert read_access_token(response.json()["access_token"]) == user.id


def test_wrong_password_is_refused(client, user):
    response = login(client, password="mauvais-mot-de-passe")

    assert response.status_code == 401

def test_archived_employee_cannot_login(client, user, session):
    user.employee.archived_at = datetime.now(UTC)
    session.commit()

    response = login(client)

    assert response.status_code == 401


def test_employees_accept_a_valid_token(client, user):
    token = login(client).json()["access_token"]

    response = client.get("/employees", headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 200
    
#exercice 2:
def test_employees_require_a_token(client):
    response = client.get("/employees")

    # Vérifier : quel code quand on n'est pas connecté ?
    assert response.status_code == 401



def test_expired_token_cannot_read_employees(client, user):
    # Préparer : un token déjà expiré, pour user.id
    token = create_access_token(user.id, lifetime=timedelta(seconds=-1))

    # Agir
    response = client.get("/employees", headers={"Authorization": f"Bearer {token}"})

    # Vérifier : la requête est refusée
    assert response.status_code == 401
    