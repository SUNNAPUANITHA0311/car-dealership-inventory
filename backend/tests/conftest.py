import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.config import settings
from app.db.database import Base
from app.api.deps import get_db
from app.main import app


# =========================================================
# TEST DATABASE
# =========================================================

test_engine = create_engine(
    settings.test_database_url,
    pool_pre_ping=True,
)

TestingSessionLocal = sessionmaker(
    bind=test_engine,
    autoflush=False,
    autocommit=False,
)


# =========================================================
# CREATE / DROP TEST DATABASE TABLES
# =========================================================

@pytest.fixture(scope="session", autouse=True)
def setup_test_database():
    """
    Create all database tables before the test session
    and remove them after all tests are completed.
    """

    Base.metadata.create_all(bind=test_engine)

    yield

    Base.metadata.drop_all(bind=test_engine)


# =========================================================
# DATABASE OVERRIDE
# =========================================================

@pytest.fixture
def override_get_db():
    """
    Override FastAPI's database dependency so all tests
    use the test PostgreSQL database.
    """

    def _override_get_db():
        db = TestingSessionLocal()

        try:
            yield db
        finally:
            db.close()

    return _override_get_db


# =========================================================
# UNAUTHENTICATED CLIENT
# =========================================================

@pytest.fixture
def client(override_get_db):
    """
    Unauthenticated TestClient.

    Used for:
    - Register
    - Login
    - Testing 401 responses
    - Testing public authentication behavior
    """

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


# =========================================================
# HELPER: CREATE AUTHENTICATED CLIENT
# =========================================================

def create_authenticated_client(
    override_get_db,
    *,
    name: str,
    email: str,
    password: str,
    role: str = "USER",
):
    """
    Create a completely independent TestClient,
    register/login a user and attach its JWT token.

    Each returned client has its own Authorization header,
    preventing admin/user token collisions.
    """

    app.dependency_overrides[get_db] = override_get_db

    test_client = TestClient(app)

    # -----------------------------------------------------
    # Register user
    # -----------------------------------------------------

    register_response = test_client.post(
        "/api/auth/register",
        json={
            "name": name,
            "email": email,
            "password": password,
        },
    )

    if register_response.status_code not in (200, 201, 409):
        test_client.close()

        pytest.fail(
            f"Registration failed: "
            f"{register_response.status_code} "
            f"{register_response.text}"
        )

    # -----------------------------------------------------
    # If a role other than USER is required, update it
    # directly in the test database.
    # -----------------------------------------------------

    if role.upper() != "USER":
        db = TestingSessionLocal()

        try:
            from app.models.user import User

            user = (
                db.query(User)
                .filter(User.email == email)
                .first()
            )

            if user is None:
                test_client.close()

                pytest.fail(
                    f"Could not find test user: {email}"
                )

            user.role = role.upper()

            db.commit()

        finally:
            db.close()

    # -----------------------------------------------------
    # Login
    # -----------------------------------------------------

    login_response = test_client.post(
        "/api/auth/login",
        json={
            "email": email,
            "password": password,
        },
    )

    if login_response.status_code != 200:
        test_client.close()

        pytest.fail(
            f"Login failed: "
            f"{login_response.status_code} "
            f"{login_response.text}"
        )

    login_data = login_response.json()

    access_token = login_data.get("access_token")

    if not access_token:
        test_client.close()

        pytest.fail(
            "Login response does not contain access_token: "
            f"{login_response.text}"
        )

    # -----------------------------------------------------
    # Attach JWT to THIS client only
    # -----------------------------------------------------

    test_client.headers.update(
        {
            "Authorization": f"Bearer {access_token}"
        }
    )

    return test_client


# =========================================================
# NORMAL AUTHENTICATED USER
# =========================================================

@pytest.fixture
def auth_client(override_get_db):
    """
    Authenticated USER client.

    Role:
        USER

    USER can:
        - View vehicles
        - Get vehicle by ID

    USER cannot:
        - Create vehicle
        - Update vehicle
        - Delete vehicle
    """

    test_client = create_authenticated_client(
        override_get_db,
        name="Vehicle Test User",
        email="vehicle_test_user@example.com",
        password="TestPassword123",
        role="USER",
    )

    yield test_client

    test_client.close()
    app.dependency_overrides.clear()


# =========================================================
# ADMIN AUTHENTICATED CLIENT
# =========================================================

@pytest.fixture
def admin_client(override_get_db):
    """
    Authenticated ADMIN client.

    ADMIN can:
        - View vehicles
        - Get vehicle by ID
        - Create vehicle
        - Update vehicle
        - Delete vehicle
    """

    test_client = create_authenticated_client(
        override_get_db,
        name="Vehicle Admin User",
        email="vehicle_admin@example.com",
        password="TestPassword123",
        role="ADMIN",
    )

    yield test_client

    test_client.close()
    app.dependency_overrides.clear()


# =========================================================
# DEALER AUTHENTICATED CLIENT
# =========================================================

@pytest.fixture
def dealer_client(override_get_db):
    """
    Authenticated DEALER client.

    DEALER can:
        - View vehicles
        - Get vehicle by ID
        - Create vehicle
        - Update vehicle
        - Delete vehicle
    """

    test_client = create_authenticated_client(
        override_get_db,
        name="Vehicle Dealer User",
        email="vehicle_dealer@example.com",
        password="TestPassword123",
        role="DEALER",
    )

    yield test_client

    test_client.close()
    app.dependency_overrides.clear()

