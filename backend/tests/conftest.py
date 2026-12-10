import os

os.environ.setdefault(
    "DATABASE_URL",
    "sqlite://",
)
import sys
import uuid
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

BACKEND_DIR = Path(__file__).resolve().parents[1]

if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from main import app as fastapi_app
from app.db.session import Base, get_db
from app.db.models import Tenant
from app.models.moderation import ModerationPolicy
from app.services.moderation import moderation_service


DEVELOPMENT_TENANT_ID = uuid.UUID(
    "00000000-0000-0000-0000-000000000001"
)


@pytest.fixture
def db_engine():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    Base.metadata.create_all(bind=engine)

    TestingSessionLocal = sessionmaker(
        bind=engine,
        autoflush=False,
        autocommit=False,
    )

    with TestingSessionLocal() as db:
        tenant = Tenant(
            id=DEVELOPMENT_TENANT_ID,
            name="ModerateIQ Test Tenant",
        )
        db.add(tenant)
        db.commit()

    yield engine

    Base.metadata.drop_all(bind=engine)
    engine.dispose()


@pytest.fixture
def client(db_engine):
    TestingSessionLocal = sessionmaker(
        bind=db_engine,
        autoflush=False,
        autocommit=False,
    )

    original_policy = moderation_service.policy
    moderation_service.update_policy(ModerationPolicy())

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    fastapi_app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(fastapi_app) as test_client:
            yield test_client
    finally:
        fastapi_app.dependency_overrides.pop(get_db, None)
        moderation_service.update_policy(original_policy)
