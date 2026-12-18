from getpass import getpass

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Employee, User
from app.security import hash_password

MIN_PASSWORD_LENGTH = 12


def main() -> None:
    email = input("E-mail de l'employé : ").strip().lower()

    with Session(engine) as session:
        employee = session.scalar(select(Employee).where(Employee.email == email))
        if employee is None:
            print("Aucun employé avec cet e-mail.")
            return
        if session.scalar(select(User).where(User.employee_id == employee.id)):
            print("Cet employé a déjà un compte.")
            return

        password = getpass("Mot de passe (rien ne s'affiche, c'est normal) : ")
        if len(password) < MIN_PASSWORD_LENGTH:
            print(f"Il faut au moins {MIN_PASSWORD_LENGTH} caractères.")
            return

        session.add(User(employee=employee, hashed_password=hash_password(password)))
        session.commit()
        print("Compte créé.")


if __name__ == "__main__":
    main()

    