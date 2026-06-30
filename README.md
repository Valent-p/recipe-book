# Recipe Book

This is a webapp implemented using FastAPI (python) and Vanilla Javascript. The aim is to demostrate complete fullstack web app.

The database used is SQLite to keep it simple and modular.

Users can create, read, update and delete (CRUD) their recipes.
Users can also view recipes created by other users. Users must be logged in to perform any action. Authentication is done using JWT tokens.

## Database Management

Alembic is used to manage the migrations.

After updating models, run:
```bash
alembic revision --autogenerate -m "MESSAGE"
```

Then run the following after confirming the migration:

```bash
alembic upgrade head
```


## SAMPLE Structure

```bash
my-fullstack-app/
│
├── backend/                  # FastAPI Application
│   ├── alembic/              # Database migration environment
│   ├── app/
│   │   ├── api/              # API router versioning and endpoints
│   │   │   └── v1/
│   │   │       ├── endpoints/# Core logic endpoints (e.g., users.py)
│   │   │       └── router.py # Combines endpoints
│   │   ├── core/             # Global configurations, security, JWT
│   │   ├── db/               # Database connection and sessions
│   │   ├── models/           # SQLAlchemy ORM data models
│   │   ├── schemas/          # Pydantic data validation schemas
│   │   ├── services/         # Reusable business logic (CRUD operations)
│   │   └── main.py           # FastAPI entry point
│   ├── tests/                # Pytest suite
│   ├── Dockerfile            # Containerization file for backend
│   └── pyproject.toml        # Backend dependencies (Poetry / Uv)
│
├── frontend/                 # UI Application (React / Next.js / Vue)
│   ├── src/
│   │   ├── assets/           # Images, fonts, styles
│   │   ├── components/       # Reusable UI elements
│   │   ├── hooks/            # Custom state hooks
│   │   ├── services/         # API request layer (Axios / Fetch client)
│   │   └── App.tsx           # Frontend root component
│   ├── Dockerfile            # Containerization file for frontend
│   └── package.json          # Node package configurations
│
├── .env                      # Local environment secrets
├── .gitignore                # Paths ignored by Git
└── docker-compose.yml        # Orchestration for local stack dev
```