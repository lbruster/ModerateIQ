
### 2. `DEVELOPMENT_LOG.md`

This records decisions and completed work so future sessions can understand why the project is in its current state.

```bash
cat > DEVELOPMENT_LOG.md <<'EOF'
# ModerateIQ — Development Log

This file records meaningful implementation milestones, technical decisions, verification results, and outstanding work.

## Project foundation

- Created the ModerateIQ repository and initial backend/frontend structure.
- Established Python and FastAPI as the backend foundation.
- Added application configuration, API documentation, and health endpoint.
- Established the goal of building an independent moderation platform rather than a WordPress-only plugin.

## Moderation engine

- Added comment input validation.
- Added a rule-based moderation service.
- Implemented approved, flagged, and rejected decisions.
- Added risk scores, categories, and reasons.
- Added configurable flag and rejection thresholds.
- Added configurable moderation categories.
- Added validation to ensure rejection threshold is greater than flag threshold.

## Automated testing

- Added unit tests for normal comments, spam, abuse, disabled categories, custom thresholds, invalid thresholds, and invalid categories.
- Added API integration tests for health, comment submission, moderation decisions, policy retrieval, policy updates, and validation.
- Added database-backed integration tests.
- Added a test fixture that creates an isolated in-memory SQLite database and development test tenant.
- Confirmed the suite can run from the repository root.

Latest verified result:

```text
16 passed, 1 warning