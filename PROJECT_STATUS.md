cat > PROJECT_STATUS.md <<'EOF'
# ModerateIQ — Project Status

Last updated: 2026-12-09

## Project objective

ModerateIQ is an independent AI-powered content moderation platform. It is being developed as a scalable service for developers, businesses, and online communities, with a REST API, configurable moderation policies, and a future administrative dashboard.

The architecture is intended to support multiple integrations and AI providers rather than being limited to WordPress.

## Current status

**Overall status:** Backend foundation and initial moderation workflow implemented. Database persistence is working. Database architecture and security work remain in progress.

**Current development focus:** Complete project documentation before beginning frontend development.

### Completed

- FastAPI backend foundation and project structure.
- Application configuration and API documentation.
- Comment submission and validation.
- Initial rule-based moderation engine.
- Moderation decisions: approved, flagged, rejected.
- Risk scores, categories, and moderation reasons.
- Configurable moderation thresholds and enabled categories.
- Automated unit and API integration tests.
- Supabase PostgreSQL connection verified.
- SQLAlchemy models and database session configured.
- Initial database tables created.
- Development tenant and default moderation policy seeded.
- Comment submissions and moderation results persisted.
- Moderation policy GET and PUT endpoints backed by the database.
- Integration tests use an isolated in-memory SQLite database.
- Test suite runs from the repository root: 16 passed.

### In progress

- Phase 4: Database and persistence architecture.
- Project documentation.
- Review and cleanup of current uncommitted changes.

### Not yet implemented

- Alembic database migrations.
- Organizations and projects as separate domain entities.
- Production tenant resolution.
- API key generation, hashing, and authentication.
- Verified tenant isolation and PostgreSQL Row Level Security.
- AI-provider integrations and contextual moderation.
- Frontend dashboard.
- WordPress and other platform integrations.
- Subscription billing, usage metering, and production SaaS deployment.

## Roadmap

The project follows this nine-phase roadmap:

1. Backend foundation — completed.
2. Comment ingestion and moderation — prototype completed.
3. Policy and testing architecture — core functionality and tests implemented.
4. Database and persistence — underway.
5. Security and authentication.
6. AI moderation.
7. Frontend dashboard.
8. Integrations.
9. SaaS and monetization.

## Current implementation details

- Backend framework: FastAPI.
- Language: Python.
- Data validation: Pydantic.
- ORM: SQLAlchemy.
- Primary database: Supabase PostgreSQL.
- Automated tests: pytest.
- Test database: in-memory SQLite.
- Frontend directory: exists, but no frontend implementation has started.
- Development environment: GitHub Codespaces.

The current development API uses a hardcoded development tenant ID. This is temporary and is not production-grade tenant isolation.

## Current verification

Latest test command:

```bash
pytest -q backend/tests