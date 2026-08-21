from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.api.deps import get_db
from app.db.database import Base
from app.core.config import settings


test_engine = create_engine(
    settings.test_database_url,
    pool_pre_ping=True,
)

TestingSessionLocal = sessionmaker(
    bind=test_engine,
    autoflush=False,
    autocommit=False,
)


def override_get_db():
    db = TestingSessionLocal()

    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


def test_register_user_successfully():
    response = client.post(
        "/api/auth/register",
        json={
            "name": "Anitha",
            "email": "anitha@example.com",
            "password": "SecurePassword123",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "Anitha"
    assert data["email"] == "anitha@example.com"
    assert data["role"] == "USER"

    assert "password" not in data
    assert "password_hash" not in data


def test_register_user_with_duplicate_email_returns_conflict():
    response = client.post(
        "/api/auth/register",
        json={
            "name": "Anitha",
            "email": "anitha@example.com",
            "password": "SecurePassword123",
        },
    )

    assert response.status_code == 409


def test_login_returns_access_token():
    response = client.post(
        "/api/auth/login",
        json={
            "email": "anitha@example.com",
            "password": "SecurePassword123",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert "access_token" in data
    assert data["token_type"] == "bearer"
    assert len(data["access_token"]) > 0
    
def test_get_me_without_token_returns_401():
    response = client.get("/api/auth/me")

    assert response.status_code == 401


def test_get_me_with_invalid_token_returns_401():
    response = client.get(
        "/api/auth/me",
        headers={
            "Authorization": "Bearer invalid-token",
        },
    )

    assert response.status_code == 401


def test_get_me_with_valid_token_returns_user():
    login_response = client.post(
        "/api/auth/login",
        json={
            "email": "anitha@example.com",
            "password": "SecurePassword123",
        },
    )

    assert login_response.status_code == 200

    token = login_response.json()["access_token"]

    response = client.get(
        "/api/auth/me",
        headers={
            "Authorization": f"Bearer {token}",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["name"] == "Anitha"
    assert data["email"] == "anitha@example.com"
    assert data["role"] == "USER"

    assert "password" not in data
    assert "password_hash" not in data