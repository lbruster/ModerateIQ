
### 3. `ARCHITECTURE.md`

This documents the architecture that exists today, not an imagined future implementation.

```bash
cat > ARCHITECTURE.md <<'EOF'
# ModerateIQ — Architecture

Last updated: 2026-12-09

## 1. Product architecture

ModerateIQ is being designed as an independent content moderation platform.

The intended architecture separates:

- Comment ingestion.
- Content validation.
- Moderation logic.
- Moderation policy management.
- Persistence.
- Authentication and tenant management.
- External integrations.
- Administrative frontend.

The backend exposes a REST API. Future clients and integrations should use the API rather than depend directly on internal moderation implementation details.

## 2. Technology stack

### Backend

- Python
- FastAPI
- Pydantic
- SQLAlchemy
- Uvicorn
- pytest

### Database

- Supabase PostgreSQL
- SQLAlchemy ORM

Alembic migrations are planned but have not yet been implemented.

### Frontend — planned

- Next.js
- TypeScript
- Cloudflare Pages deployment

The frontend directory currently exists but does not yet contain an implemented application.

### Development environment

- GitHub repository: https://github.com/lbruster/ModerateIQ
- GitHub Codespaces
- Python 3.14.2
- pytest 9.2.0

Local Docker is not part of the current development workflow.

## 3. Backend structure

Current relevant structure:

```text
backend/
├── main.py
├── app/
│   ├── api/
│   │   ├── comments.py
│   │   ├── policies.py
│   │   └── v1/
│   ├── core/
│   │   └── config.py
│   ├── db/
│   │   ├── models.py
│   │   └── session.py
│   ├── models/
│   │   ├── comment.py
│   │   └── moderation.py
│   ├── repositories/
│   ├── schemas/
│   └── services/
│       └── moderation.py
└── tests/
    ├── conftest.py
    ├── test_api_integration.py
    └── test_moderation.py