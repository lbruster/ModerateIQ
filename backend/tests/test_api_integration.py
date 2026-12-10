
from sqlalchemy.orm import Session

from main import app
from app.db.models import CommentRecord, ModerationResultRecord
import uuid

def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_submit_normal_comment(client, db_engine):
    response = client.post(
        "/comments/",
        json={
            "content": "I really enjoyed this article!",
            "author_name": "John"
        }
    )

    assert response.status_code == 201

    data = response.json()["data"]
    comment_id = data["comment"]["id"]

    assert data["moderation"]["decision"] == "approved"
    assert data["moderation"]["risk_score"] == 0.0

    with Session(db_engine) as db:
        saved_comment = db.get(CommentRecord, uuid.UUID(comment_id))

        assert saved_comment is not None
        assert saved_comment.content == "I really enjoyed this article!"
        assert saved_comment.author_name == "John"

        saved_moderation = db.query(
            ModerationResultRecord
        ).filter_by(
            comment_id=saved_comment.id
        ).one()

        assert saved_moderation.decision == "approved"


def test_submit_spam_comment(client, db_engine):
    response = client.post(
        "/comments/",
        json={
            "content": "Buy now! Free money!"
        }
    )

    assert response.status_code == 201

    data = response.json()["data"]
    comment_id = data["comment"]["id"]

    assert data["moderation"]["decision"] == "flagged"
    assert "spam" in data["moderation"]["categories"]

    with Session(db_engine) as db:
        saved_comment = db.get(CommentRecord, uuid.UUID(comment_id))

        assert saved_comment is not None

        saved_moderation = db.query(
            ModerationResultRecord
        ).filter_by(
            comment_id=saved_comment.id
        ).one()

        assert saved_moderation.decision == "flagged"
        assert saved_moderation.risk_score == 0.85


def test_submit_abusive_comment(client, db_engine):
    response = client.post(
        "/comments/",
        json={
            "content": "You are an idiot"
        }
    )

    assert response.status_code == 201

    data = response.json()["data"]
    comment_id = data["comment"]["id"]

    assert data["moderation"]["decision"] == "rejected"

    with Session(db_engine) as db:
        saved_comment = db.get(CommentRecord, uuid.UUID(comment_id))

        assert saved_comment is not None

        saved_moderation = db.query(
            ModerationResultRecord
        ).filter_by(
            comment_id=saved_comment.id
        ).one()

        assert saved_moderation.decision == "rejected"


def test_submit_empty_comment(client):
    response = client.post(
        "/comments/",
        json={
            "content": ""
        }
    )

    assert response.status_code == 422


def test_get_moderation_policy(client):
    response = client.get("/policies/")

    assert response.status_code == 200
    assert response.json()["policy"]["flag_threshold"] == 0.70
    assert response.json()["policy"]["reject_threshold"] == 0.90


def test_update_moderation_policy(client):
    response = client.put(
        "/policies/",
        json={
            "flag_threshold": 0.60,
            "reject_threshold": 0.95,
            "enabled_categories": ["spam", "abuse"]
        }
    )

    assert response.status_code == 200
    assert response.json()["policy"]["flag_threshold"] == 0.60


def test_invalid_moderation_policy(client):
    response = client.put(
        "/policies/",
        json={
            "flag_threshold": 0.95,
            "reject_threshold": 0.70,
            "enabled_categories": ["spam", "abuse"]
        }
    )

    assert response.status_code == 422

def test_saved_policy_changes_moderation_decision(client):
    # Set a custom policy with a higher flag threshold.
    update_response = client.put(
        "/policies/",
        json={
            "flag_threshold": 0.90,
            "reject_threshold": 0.99,
            "enabled_categories": ["spam", "abuse"],
        },
    )

    assert update_response.status_code == 200

    # Verify the policy was persisted and can be retrieved.
    get_response = client.get("/policies/")

    assert get_response.status_code == 200
    saved_policy = get_response.json()["policy"]

    assert saved_policy["flag_threshold"] == 0.90
    assert saved_policy["reject_threshold"] == 0.99

    # Spam normally scores 0.85.
    # With a flag threshold of 0.90, it should now be approved.
    comment_response = client.post(
        "/comments/",
        json={
            "content": "Buy now! Free money!",
            "author_name": "Policy Test",
        },
    )

    assert comment_response.status_code == 201

    moderation = comment_response.json()["data"]["moderation"]

    assert moderation["risk_score"] == 0.85
    assert moderation["decision"] == "approved"
