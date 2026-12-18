# HR AI Agent

Application RH avec un agent IA, construite pas à pas en Scrum pour apprendre chaque partie du code.

À terme, elle permettra de :

- automatiser l'onboarding des employés ;
- générer des documents RH ;
- organiser les demandes des employés ;
- gérer les congés.

## État du projet

Sprint 0 (fondations) terminé. Prochain sprint : employés, connexion et rôles.

| Ticket | Contenu | Statut |
|---|---|---|
| HR-1 | API FastAPI avec une route `/health` et son test | Fait |
| HR-2 | Base PostgreSQL avec Docker, migrations Alembic | Fait |
| HR-3 | Page Next.js reliée à l'API | Fait |

## Technologies

- Backend : Python, FastAPI, Pydantic, SQLAlchemy, Alembic, pytest
- Base de données : PostgreSQL, lancée avec Docker Compose
- Frontend : Next.js, React, TypeScript, Tailwind CSS
- Prévu : un LLM pour la partie agent

## Structure

```
hr-ai-agent/
├── .env.example             # modèle des réglages de la base
├── docker-compose.yml       # PostgreSQL
├── backend/
│   ├── app/
│   │   ├── config.py        # lit les réglages dans .env
│   │   ├── database.py      # connexion à PostgreSQL
│   │   ├── main.py          # l'API et ses routes
│   │   └── models.py        # les tables
│   ├── migrations/          # l'historique de la structure de la base
│   ├── tests/
│   └── requirements.txt
└── frontend/
    ├── .env.example         # modèle de l'adresse de l'API
    └── app/
        └── page.tsx         # affiche l'état de l'API
```

## Lancer le projet

Il faut Docker, Python 3 et Node.js 20.9 ou plus.

### 1. La base de données

```bash
git clone https://github.com/Swiren6/hr-ai-agent.git
cd hr-ai-agent
cp .env.example .env           # puis choisis ton mot de passe
docker compose up -d
```

### 2. Le backend

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate      # Windows : .venv\Scripts\activate
pip install -r requirements.txt
alembic upgrade head
fastapi dev app/main.py
```

### 3. Le frontend

Dans un deuxième terminal, depuis la racine du projet :

```bash
cd frontend
cp .env.example .env.local
npm install
npm run dev
```

La page http://localhost:3000 affiche « API connectée » quand le backend répond.

## Routes de l'API

| Route | Rôle |
|---|---|
| `GET /health` | Dit que l'API fonctionne, avec sa version |
| `GET /health/db` | Vérifie que la base répond, sinon renvoie 503 |

Documentation interactive : http://localhost:8000/docs

## Lancer les tests

Depuis `backend/`, avec l'environnement virtuel activé et la base lancée :

```bash
python -m pytest
```

## Ce que j'ai appris

### HR-1

- Isoler les librairies d'un projet avec un environnement virtuel.
- Décrire la forme d'une réponse avec un modèle Pydantic.
- Écrire le test avant le code (TDD).
- Ignorer les fichiers générés et les secrets avec `.gitignore`.

### HR-2

- Lancer PostgreSQL dans un conteneur et garder les données dans un volume.
- Trouver un conflit de port : un autre PostgreSQL répondait à la place du conteneur, et l'absence d'erreur dans les logs l'a révélé.
- Garder chaque réglage à un seul endroit, dans `.env`.
- Relire une migration avant de l'appliquer : Alembic voulait supprimer une table créée à la main.

### HR-3

- Appeler une API depuis Next.js et gérer trois états : chargement, succès, erreur.
- Comprendre le CORS : c'est le navigateur qui bloque la réponse, pas l'API.
- Le CORS ne protège pas les données : il faut une connexion et des rôles.
