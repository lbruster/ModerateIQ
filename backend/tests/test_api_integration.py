from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_submit_normal_comment():
    response = client.post(
        "/comments/",
        json={
            "content": "I really enjoyed this article!",
            "author_name": "John"
        }
    )

    assert response.status_code == 201

    data = response.json()["data"]["moderation"]

    assert data["decision"] == "approved"
    assert data["risk_score"] == 0.0


def test_submit_spam_comment():
    response = client.post(
        "/comments/",
        json={
            "content": "Buy now! Free money!"
        }
    )

    assert response.status_code == 201

    data = response.json()["data"]["moderation"]

    assert data["decision"] == "flagged"
    assert "spam" in data["categories"]


def test_submit_empty_comment():
    response = client.post(
        "/comments/",
        json={
            "content": ""
        }
    )

    assert response.status_code == 422


def test_get_moderation_policy():
    response = client.get("/policies/")

    assert response.status_code == 200
    assert response.json()["policy"]["flag_threshold"] == 0.70
    assert response.json()["policy"]["reject_threshold"] == 0.90


def test_update_moderation_policy():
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


def test_invalid_moderation_policy():
    response = client.put(
        "/policies/",
        json={
            "flag_threshold": 0.95,
            "reject_threshold": 0.70,
            "enabled_categories": ["spam", "abuse"]
        }
    )

    assert response.status_code == 422