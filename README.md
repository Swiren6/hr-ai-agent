# HR AI Agent

Application RH avec un agent IA, construite pas à pas en Scrum pour apprendre chaque partie du code.

À terme, elle permettra de :

- automatiser l'onboarding des employés ;
- générer des documents RH ;
- organiser les demandes des employés ;
- gérer les congés.

## État du projet

Sprint 0 (fondations) en cours.

| Ticket | Contenu | Statut |
|---|---|---|
| HR-1 | API FastAPI avec une route `/health` et son test | Fait |
| HR-2 | Base PostgreSQL avec Docker | À faire |
| HR-3 | Page Next.js reliée à l'API | À faire |

## Technologies

- Aujourd'hui : Python, FastAPI, Pydantic, pytest
- Prévu : PostgreSQL, Next.js, un LLM

## Structure

```
hr-ai-agent/
├── .gitignore
├── README.md
└── backend/
    ├── app/
    │   ├── __init__.py
    │   └── main.py          # l'API et la route /health
    └── tests/
        └── test_health.py   # le test de /health
```

## Lancer le projet

```bash
git clone https://github.com/Swiren6/hr-ai-agent.git
cd hr-ai-agent
cp .env.example .env           # puis choisis ton mot de passe
docker compose up -d
cd backend
python3 -m venv .venv
source .venv/bin/activate      # Windows : .venv\Scripts\activate
pip install -r requirements.txt
alembic upgrade head
fastapi dev app/main.py
```

- API : http://localhost:8000/health
- Documentation interactive : http://localhost:8000/docs

Réponse de `/health` :

```json
{"status": "ok", "service": "hr-ai-agent", "version": "0.1.0"}
```

## Lancer les tests

Depuis `backend/`, avec l'environnement virtuel activé :

```bash
python -m pytest
```

## Ce que j'ai appris

### HR-1

- Isoler les librairies d'un projet avec un environnement virtuel.
- Décrire la forme d'une réponse avec un modèle Pydantic.
- Écrire le test avant le code (TDD).
- Ignorer les fichiers générés et les secrets avec `.gitignore`.
